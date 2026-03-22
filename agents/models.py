from django.db import models
from django.conf import settings
from django.utils.text import slugify


class AgentCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True, default='')
    icon = models.CharField(max_length=50, blank=True, default='')

    class Meta:
        verbose_name_plural = 'Agent categories'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class AgentTag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Agent(models.Model):
    AGENT_TYPE_CHOICES = [
        ('chatbot', 'Chatbot'),
        ('automation', 'Automation'),
        ('tool', 'Tool'),
        ('assistant', 'Assistant'),
    ]
    PLATFORM_CHOICES = [
        ('openai', 'OpenAI'),
        ('anthropic', 'Anthropic'),
        ('custom', 'Custom'),
        ('other', 'Other'),
    ]
    PRICING_CHOICES = [
        ('free', 'Free'),
        ('freemium', 'Freemium'),
        ('paid', 'Paid'),
        ('subscription', 'Subscription'),
    ]

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    tagline = models.CharField(max_length=300, blank=True, default='')
    description = models.TextField(blank=True, default='')
    category = models.ForeignKey(
        AgentCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='agents'
    )
    creator = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='created_agents'
    )
    agent_type = models.CharField(max_length=20, choices=AGENT_TYPE_CHOICES, default='assistant')
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES, default='other')
    pricing_type = models.CharField(max_length=20, choices=PRICING_CHOICES, default='free')
    price_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    icon_url = models.URLField(blank=True, default='')
    website_url = models.URLField(blank=True, default='')
    api_endpoint = models.URLField(blank=True, default='')
    screenshot_urls = models.JSONField(default=list, blank=True)
    tags = models.ManyToManyField(AgentTag, blank=True, related_name='agents')
    version = models.CharField(max_length=20, blank=True, default='1.0.0')
    is_published = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    avg_rating = models.FloatField(default=0)
    review_count = models.IntegerField(default=0)
    install_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while Agent.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base_slug}-{counter}'
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def update_rating_stats(self):
        from reviews.models import AgentReview
        reviews = AgentReview.objects.filter(agent=self)
        count = reviews.count()
        self.review_count = count
        if count > 0:
            self.avg_rating = round(reviews.aggregate(models.Avg('rating'))['rating__avg'], 2)
        else:
            self.avg_rating = 0
        self.save(update_fields=['avg_rating', 'review_count'])


class AgentInstall(models.Model):
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE, related_name='installs')
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='installed_agents'
    )
    installed_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('agent', 'user')

    def __str__(self):
        return f'{self.user.username} installed {self.agent.name}'
