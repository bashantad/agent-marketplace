from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from agents.models import Agent
from .models import AgentReview


class ReviewAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.creator = User.objects.create_user(
            username='creator', email='c@test.com', password='pass1234'
        )
        self.reviewer = User.objects.create_user(
            username='reviewer', email='r@test.com', password='pass1234'
        )
        self.agent = Agent.objects.create(
            name='Test Agent',
            creator=self.creator,
            is_published=True,
        )

    def test_list_reviews(self):
        AgentReview.objects.create(
            agent=self.agent, user=self.reviewer, rating=5,
            title='Great', body='Excellent agent'
        )
        res = self.client.get(f'/api/agents/{self.agent.pk}/reviews/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res.data), 1)

    def test_create_review(self):
        self.client.force_authenticate(user=self.reviewer)
        res = self.client.post(f'/api/agents/{self.agent.pk}/reviews/create/', {
            'rating': 4,
            'title': 'Good agent',
            'body': 'Works well',
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertEqual(res.data['rating'], 4)
        # Verify avg_rating updated
        self.agent.refresh_from_db()
        self.assertEqual(self.agent.avg_rating, 4.0)
        self.assertEqual(self.agent.review_count, 1)

    def test_update_review(self):
        self.client.force_authenticate(user=self.reviewer)
        # Create
        self.client.post(f'/api/agents/{self.agent.pk}/reviews/create/', {
            'rating': 3,
        }, format='json')
        # Update (same endpoint)
        res = self.client.post(f'/api/agents/{self.agent.pk}/reviews/create/', {
            'rating': 5,
            'title': 'Updated',
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data['rating'], 5)
        self.assertEqual(AgentReview.objects.filter(agent=self.agent, user=self.reviewer).count(), 1)

    def test_create_review_unauthenticated(self):
        res = self.client.post(f'/api/agents/{self.agent.pk}/reviews/create/', {
            'rating': 5,
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_delete_own_review(self):
        self.client.force_authenticate(user=self.reviewer)
        review = AgentReview.objects.create(
            agent=self.agent, user=self.reviewer, rating=5
        )
        res = self.client.delete(
            f'/api/agents/{self.agent.pk}/reviews/{review.pk}/delete/'
        )
        self.assertEqual(res.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(AgentReview.objects.filter(pk=review.pk).exists())
        # Verify stats reset
        self.agent.refresh_from_db()
        self.assertEqual(self.agent.review_count, 0)
        self.assertEqual(self.agent.avg_rating, 0)

    def test_delete_other_user_review(self):
        other = User.objects.create_user(username='other', password='pass1234')
        review = AgentReview.objects.create(
            agent=self.agent, user=self.reviewer, rating=4
        )
        self.client.force_authenticate(user=other)
        res = self.client.delete(
            f'/api/agents/{self.agent.pk}/reviews/{review.pk}/delete/'
        )
        self.assertEqual(res.status_code, status.HTTP_404_NOT_FOUND)

    def test_invalid_rating(self):
        self.client.force_authenticate(user=self.reviewer)
        res = self.client.post(f'/api/agents/{self.agent.pk}/reviews/create/', {
            'rating': 6,
        }, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)
