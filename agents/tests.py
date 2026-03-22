from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import Agent, AgentCategory, AgentInstall


class CategoryAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.cat = AgentCategory.objects.create(name='Chatbots', slug='chatbots')

    def test_list_categories(self):
        res = self.client.get('/api/categories/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res.data), 1)
        self.assertEqual(res.data[0]['name'], 'Chatbots')


class AgentAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='creator', email='c@test.com', password='pass1234'
        )
        self.other_user = User.objects.create_user(
            username='other', email='o@test.com', password='pass1234'
        )
        self.cat = AgentCategory.objects.create(name='Dev Tools', slug='dev-tools')
        self.agent = Agent.objects.create(
            name='Test Agent',
            tagline='A test agent',
            description='Description here',
            category=self.cat,
            creator=self.user,
            agent_type='tool',
            platform='custom',
            pricing_type='free',
            is_published=True,
        )

    def test_list_agents(self):
        res = self.client.get('/api/agents/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['count'], 1)

    def test_list_agents_search(self):
        res = self.client.get('/api/agents/?q=test')
        self.assertEqual(res.data['count'], 1)
        res = self.client.get('/api/agents/?q=nonexistent')
        self.assertEqual(res.data['count'], 0)

    def test_list_agents_filter_category(self):
        res = self.client.get('/api/agents/?category=dev-tools')
        self.assertEqual(res.data['count'], 1)
        res = self.client.get('/api/agents/?category=other')
        self.assertEqual(res.data['count'], 0)

    def test_list_agents_filter_type(self):
        res = self.client.get('/api/agents/?agent_type=tool')
        self.assertEqual(res.data['count'], 1)
        res = self.client.get('/api/agents/?agent_type=chatbot')
        self.assertEqual(res.data['count'], 0)

    def test_list_agents_excludes_unpublished(self):
        Agent.objects.create(
            name='Draft Agent', creator=self.user, is_published=False
        )
        res = self.client.get('/api/agents/')
        self.assertEqual(res.data['count'], 1)

    def test_agent_detail(self):
        res = self.client.get(f'/api/agents/{self.agent.pk}/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['name'], 'Test Agent')

    def test_create_agent_authenticated(self):
        self.client.force_authenticate(user=self.user)
        res = self.client.post('/api/agents/create/', {
            'name': 'New Agent',
            'tagline': 'New tagline',
            'agent_type': 'chatbot',
            'platform': 'openai',
            'pricing_type': 'free',
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertEqual(res.data['name'], 'New Agent')

    def test_create_agent_unauthenticated(self):
        res = self.client.post('/api/agents/create/', {
            'name': 'Fail Agent',
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_update_own_agent(self):
        self.client.force_authenticate(user=self.user)
        res = self.client.put(f'/api/agents/{self.agent.pk}/update/', {
            'tagline': 'Updated tagline',
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['tagline'], 'Updated tagline')

    def test_update_other_user_agent(self):
        self.client.force_authenticate(user=self.other_user)
        res = self.client.put(f'/api/agents/{self.agent.pk}/update/', {
            'tagline': 'Hacked',
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_own_agent(self):
        self.client.force_authenticate(user=self.user)
        res = self.client.delete(f'/api/agents/{self.agent.pk}/delete/')
        self.assertEqual(res.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Agent.objects.filter(pk=self.agent.pk).exists())

    def test_delete_other_user_agent(self):
        self.client.force_authenticate(user=self.other_user)
        res = self.client.delete(f'/api/agents/{self.agent.pk}/delete/')
        self.assertEqual(res.status_code, status.HTTP_404_NOT_FOUND)

    def test_my_agents(self):
        self.client.force_authenticate(user=self.user)
        res = self.client.get('/api/agents/mine/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res.data), 1)

    def test_install_uninstall(self):
        self.client.force_authenticate(user=self.other_user)
        # Install
        res = self.client.post(f'/api/agents/{self.agent.pk}/install/')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertTrue(
            AgentInstall.objects.filter(
                agent=self.agent, user=self.other_user, is_active=True
            ).exists()
        )
        # Uninstall
        res = self.client.post(f'/api/agents/{self.agent.pk}/uninstall/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        install = AgentInstall.objects.get(agent=self.agent, user=self.other_user)
        self.assertFalse(install.is_active)

    def test_installed_agents(self):
        self.client.force_authenticate(user=self.other_user)
        AgentInstall.objects.create(agent=self.agent, user=self.other_user, is_active=True)
        res = self.client.get('/api/agents/installed/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res.data), 1)
