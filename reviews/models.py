from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator


class AgentReview(models.Model):
    agent = models.ForeignKey(
        'agents.Agent', on_delete=models.CASCADE, related_name='reviews'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews'
    )
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    title = models.CharField(max_length=200, blank=True, default='')
    body = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('agent', 'user')
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username} - {self.agent.name} ({self.rating}/5)'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.agent.update_rating_stats()

    def delete(self, *args, **kwargs):
        agent = self.agent
        super().delete(*args, **kwargs)
        agent.update_rating_stats()
