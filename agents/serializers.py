from rest_framework import serializers
from django.contrib.auth.models import User
from .models import AgentCategory, AgentTag, Agent, AgentInstall


class AgentCategorySerializer(serializers.ModelSerializer):
    agent_count = serializers.IntegerField(read_only=True, required=False)

    class Meta:
        model = AgentCategory
        fields = ['id', 'name', 'slug', 'description', 'icon', 'agent_count']


class AgentTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = AgentTag
        fields = ['id', 'name']


class CreatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']


class AgentListSerializer(serializers.ModelSerializer):
    creator = CreatorSerializer(read_only=True)
    category = AgentCategorySerializer(read_only=True)
    is_installed = serializers.SerializerMethodField()

    class Meta:
        model = Agent
        fields = [
            'id', 'name', 'slug', 'tagline', 'category', 'creator',
            'agent_type', 'platform', 'pricing_type', 'price_amount',
            'icon_url', 'avg_rating', 'review_count', 'install_count',
            'is_featured', 'is_published', 'created_at', 'is_installed',
        ]

    def get_is_installed(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return AgentInstall.objects.filter(
                agent=obj, user=request.user, is_active=True
            ).exists()
        return False


class AgentDetailSerializer(serializers.ModelSerializer):
    creator = CreatorSerializer(read_only=True)
    category = AgentCategorySerializer(read_only=True)
    tags = AgentTagSerializer(many=True, read_only=True)
    is_installed = serializers.SerializerMethodField()

    class Meta:
        model = Agent
        fields = [
            'id', 'name', 'slug', 'tagline', 'description',
            'category', 'creator', 'agent_type', 'platform',
            'pricing_type', 'price_amount', 'icon_url', 'website_url',
            'api_endpoint', 'screenshot_urls', 'tags', 'version',
            'is_published', 'is_featured', 'avg_rating', 'review_count',
            'install_count', 'created_at', 'updated_at', 'is_installed',
        ]

    def get_is_installed(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return AgentInstall.objects.filter(
                agent=obj, user=request.user, is_active=True
            ).exists()
        return False


class AgentCreateUpdateSerializer(serializers.ModelSerializer):
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=AgentCategory.objects.all(), source='category',
        required=False, allow_null=True,
    )
    tag_names = serializers.ListField(
        child=serializers.CharField(max_length=50),
        required=False, write_only=True,
    )

    class Meta:
        model = Agent
        fields = [
            'name', 'tagline', 'description', 'category_id',
            'agent_type', 'platform', 'pricing_type', 'price_amount',
            'icon_url', 'website_url', 'api_endpoint', 'screenshot_urls',
            'tag_names', 'version', 'is_published',
        ]

    def create(self, validated_data):
        tag_names = validated_data.pop('tag_names', [])
        agent = Agent.objects.create(**validated_data)
        self._set_tags(agent, tag_names)
        return agent

    def update(self, instance, validated_data):
        tag_names = validated_data.pop('tag_names', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if tag_names is not None:
            self._set_tags(instance, tag_names)
        return instance

    def _set_tags(self, agent, tag_names):
        tags = []
        for name in tag_names:
            tag, _ = AgentTag.objects.get_or_create(name=name.strip().lower())
            tags.append(tag)
        agent.tags.set(tags)
