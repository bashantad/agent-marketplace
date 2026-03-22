from rest_framework import serializers
from django.contrib.auth.models import User
from .models import AgentReview


class ReviewUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']


class AgentReviewSerializer(serializers.ModelSerializer):
    user = ReviewUserSerializer(read_only=True)

    class Meta:
        model = AgentReview
        fields = ['id', 'agent', 'user', 'rating', 'title', 'body', 'created_at', 'updated_at']
        read_only_fields = ['id', 'agent', 'user', 'created_at', 'updated_at']


class AgentReviewCreateSerializer(serializers.Serializer):
    rating = serializers.IntegerField(min_value=1, max_value=5)
    title = serializers.CharField(max_length=200, required=False, default='')
    body = serializers.CharField(required=False, default='')
