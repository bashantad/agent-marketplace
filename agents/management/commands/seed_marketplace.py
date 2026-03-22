from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from agents.models import AgentCategory, Agent, AgentInstall
from reviews.models import AgentReview


class Command(BaseCommand):
    help = 'Seed the marketplace with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding marketplace data...')

        # Create users
        users = []
        for uname in ['alice', 'bob', 'charlie', 'diana']:
            user, _ = User.objects.get_or_create(
                username=uname,
                defaults={'email': f'{uname}@example.com'}
            )
            user.set_password('password123')
            user.save()
            users.append(user)

        # Create categories
        categories_data = [
            ('Chatbots', 'chatbots', 'Conversational AI agents', '💬'),
            ('Automation', 'automation', 'Workflow automation agents', '⚡'),
            ('Productivity', 'productivity', 'Boost your productivity', '📈'),
            ('Research', 'research', 'Research and analysis agents', '🔬'),
            ('Creative', 'creative', 'Creative and content generation', '🎨'),
            ('Data Analysis', 'data-analysis', 'Data processing and analytics', '📊'),
            ('Customer Support', 'customer-support', 'Customer service agents', '🎧'),
            ('Dev Tools', 'dev-tools', 'Developer productivity tools', '🛠️'),
        ]
        categories = {}
        for name, slug, desc, icon in categories_data:
            cat, _ = AgentCategory.objects.get_or_create(
                slug=slug,
                defaults={'name': name, 'description': desc, 'icon': icon}
            )
            categories[slug] = cat

        # Create agents
        agents_data = [
            {
                'name': 'ChatGenius Pro',
                'tagline': 'Your intelligent conversational companion',
                'description': 'ChatGenius Pro is an advanced chatbot powered by state-of-the-art language models. It handles customer inquiries, provides recommendations, and engages in natural conversations.',
                'category': categories['chatbots'],
                'creator': users[0],
                'agent_type': 'chatbot',
                'platform': 'openai',
                'pricing_type': 'freemium',
                'price_amount': 0,
                'is_published': True,
                'is_featured': True,
            },
            {
                'name': 'AutoFlow',
                'tagline': 'Automate your workflows with AI',
                'description': 'AutoFlow connects to your favorite tools and automates repetitive tasks. Set up triggers, actions, and let AI handle the rest.',
                'category': categories['automation'],
                'creator': users[1],
                'agent_type': 'automation',
                'platform': 'custom',
                'pricing_type': 'subscription',
                'price_amount': 29.99,
                'is_published': True,
                'is_featured': True,
            },
            {
                'name': 'ResearchBot',
                'tagline': 'AI-powered research assistant',
                'description': 'ResearchBot scours the web, academic papers, and databases to compile comprehensive research reports on any topic.',
                'category': categories['research'],
                'creator': users[2],
                'agent_type': 'assistant',
                'platform': 'anthropic',
                'pricing_type': 'paid',
                'price_amount': 49.99,
                'is_published': True,
            },
            {
                'name': 'CodeReview AI',
                'tagline': 'Automated code review and suggestions',
                'description': 'Get instant code reviews, bug detection, and improvement suggestions powered by AI. Supports Python, JavaScript, Go, and more.',
                'category': categories['dev-tools'],
                'creator': users[0],
                'agent_type': 'tool',
                'platform': 'anthropic',
                'pricing_type': 'free',
                'price_amount': 0,
                'is_published': True,
                'is_featured': True,
            },
            {
                'name': 'ContentCraft',
                'tagline': 'Generate engaging content in seconds',
                'description': 'ContentCraft creates blog posts, social media content, marketing copy, and more. Customize tone, style, and length to match your brand.',
                'category': categories['creative'],
                'creator': users[3],
                'agent_type': 'assistant',
                'platform': 'openai',
                'pricing_type': 'freemium',
                'price_amount': 0,
                'is_published': True,
            },
            {
                'name': 'DataSense',
                'tagline': 'Turn data into actionable insights',
                'description': 'DataSense analyzes your datasets, generates visualizations, and provides statistical summaries. Upload CSV, Excel, or connect to databases.',
                'category': categories['data-analysis'],
                'creator': users[1],
                'agent_type': 'tool',
                'platform': 'custom',
                'pricing_type': 'subscription',
                'price_amount': 19.99,
                'is_published': True,
            },
            {
                'name': 'SupportHero',
                'tagline': '24/7 AI customer support agent',
                'description': 'SupportHero handles customer tickets, answers FAQs, escalates complex issues, and learns from your knowledge base.',
                'category': categories['customer-support'],
                'creator': users[2],
                'agent_type': 'chatbot',
                'platform': 'openai',
                'pricing_type': 'subscription',
                'price_amount': 99.99,
                'is_published': True,
            },
            {
                'name': 'TaskMaster',
                'tagline': 'Your personal productivity agent',
                'description': 'TaskMaster manages your to-do lists, schedules meetings, sends reminders, and prioritizes your work using AI.',
                'category': categories['productivity'],
                'creator': users[3],
                'agent_type': 'assistant',
                'platform': 'anthropic',
                'pricing_type': 'free',
                'price_amount': 0,
                'is_published': True,
            },
            {
                'name': 'BugHunter',
                'tagline': 'Automated bug detection and fixing',
                'description': 'BugHunter scans your codebase for bugs, security vulnerabilities, and performance issues. Provides automated fixes.',
                'category': categories['dev-tools'],
                'creator': users[0],
                'agent_type': 'tool',
                'platform': 'custom',
                'pricing_type': 'paid',
                'price_amount': 79.99,
                'is_published': True,
            },
            {
                'name': 'EmailWizard',
                'tagline': 'AI-powered email drafting and management',
                'description': 'EmailWizard drafts professional emails, summarizes long threads, and suggests optimal send times.',
                'category': categories['productivity'],
                'creator': users[1],
                'agent_type': 'assistant',
                'platform': 'openai',
                'pricing_type': 'freemium',
                'price_amount': 0,
                'is_published': True,
            },
            {
                'name': 'ArtisanAI',
                'tagline': 'Create stunning visuals with AI',
                'description': 'ArtisanAI generates images, logos, and designs from text descriptions. Perfect for designers and marketers.',
                'category': categories['creative'],
                'creator': users[3],
                'agent_type': 'tool',
                'platform': 'custom',
                'pricing_type': 'paid',
                'price_amount': 14.99,
                'is_published': True,
            },
            {
                'name': 'TranslateBot',
                'tagline': 'Real-time AI translation for 100+ languages',
                'description': 'TranslateBot provides accurate, context-aware translations. Supports documents, conversations, and API integration.',
                'category': categories['chatbots'],
                'creator': users[2],
                'agent_type': 'chatbot',
                'platform': 'anthropic',
                'pricing_type': 'free',
                'price_amount': 0,
                'is_published': True,
            },
        ]

        created_agents = []
        for data in agents_data:
            agent, _ = Agent.objects.get_or_create(
                name=data['name'],
                defaults=data,
            )
            created_agents.append(agent)

        # Create some reviews
        reviews_data = [
            (created_agents[0], users[1], 5, 'Amazing chatbot!', 'Really impressed with the conversation quality.'),
            (created_agents[0], users[2], 4, 'Very good', 'Works well for most use cases. Could improve on technical topics.'),
            (created_agents[1], users[0], 5, 'Game changer', 'Automated 80% of my repetitive tasks. Highly recommend!'),
            (created_agents[1], users[3], 4, 'Great automation', 'Easy to set up and reliable. Worth the subscription.'),
            (created_agents[2], users[0], 3, 'Decent research tool', 'Good for basic research but struggles with niche topics.'),
            (created_agents[3], users[1], 5, 'Must-have for developers', 'Catches bugs I would have missed. The suggestions are spot-on.'),
            (created_agents[3], users[3], 5, 'Excellent tool', 'Saves me hours on code reviews. Free is a steal!'),
            (created_agents[4], users[0], 4, 'Great content generator', 'Produces high-quality content. Needs minor editing.'),
            (created_agents[6], users[0], 4, 'Solid support agent', 'Handles most customer queries well.'),
            (created_agents[7], users[1], 5, 'Love this!', 'Best productivity tool I have used. Keeps me organized.'),
        ]

        for agent, user, rating, title, body in reviews_data:
            AgentReview.objects.get_or_create(
                agent=agent, user=user,
                defaults={'rating': rating, 'title': title, 'body': body}
            )

        # Create some installs
        for i, agent in enumerate(created_agents[:8]):
            for user in users[:i % 4 + 1]:
                AgentInstall.objects.get_or_create(
                    agent=agent, user=user,
                    defaults={'is_active': True}
                )
            agent.install_count = AgentInstall.objects.filter(agent=agent, is_active=True).count()
            agent.save(update_fields=['install_count'])

        self.stdout.write(self.style.SUCCESS(
            f'Seeded {len(created_agents)} agents, {len(reviews_data)} reviews, 4 users'
        ))
