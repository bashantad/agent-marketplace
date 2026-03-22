from django.db.models import Q, Count
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination

from .models import Agent, AgentCategory, AgentInstall
from .serializers import (
    AgentListSerializer,
    AgentDetailSerializer,
    AgentCreateUpdateSerializer,
    AgentCategorySerializer,
)


class AgentPagination(PageNumberPagination):
    page_size = 12
    page_size_query_param = 'page_size'
    max_page_size = 50


@api_view(['GET'])
@permission_classes([AllowAny])
def category_list(request):
    categories = AgentCategory.objects.annotate(
        agent_count=Count('agents', filter=Q(agents__is_published=True))
    )
    serializer = AgentCategorySerializer(categories, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def agent_list(request):
    queryset = Agent.objects.filter(is_published=True).select_related('creator', 'category')

    # Search
    q = request.query_params.get('q')
    if q:
        queryset = queryset.filter(
            Q(name__icontains=q) | Q(tagline__icontains=q) | Q(description__icontains=q)
        )

    # Filter by category
    category = request.query_params.get('category')
    if category:
        queryset = queryset.filter(category__slug=category)

    # Filter by agent type
    agent_type = request.query_params.get('agent_type')
    if agent_type:
        queryset = queryset.filter(agent_type=agent_type)

    # Filter by pricing
    pricing = request.query_params.get('pricing')
    if pricing:
        queryset = queryset.filter(pricing_type=pricing)

    # Sort
    sort = request.query_params.get('sort', 'newest')
    if sort == 'popular':
        queryset = queryset.order_by('-install_count')
    elif sort == 'top_rated':
        queryset = queryset.order_by('-avg_rating')
    else:
        queryset = queryset.order_by('-created_at')

    paginator = AgentPagination()
    page = paginator.paginate_queryset(queryset, request)
    serializer = AgentListSerializer(page, many=True, context={'request': request})
    return paginator.get_paginated_response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def agent_create(request):
    serializer = AgentCreateUpdateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    agent = serializer.save(creator=request.user)
    return Response(
        AgentDetailSerializer(agent, context={'request': request}).data,
        status=status.HTTP_201_CREATED,
    )


@api_view(['GET'])
@permission_classes([AllowAny])
def agent_detail(request, pk):
    try:
        agent = Agent.objects.select_related('creator', 'category').prefetch_related('tags').get(pk=pk)
    except Agent.DoesNotExist:
        return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
    serializer = AgentDetailSerializer(agent, context={'request': request})
    return Response(serializer.data)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def agent_update(request, pk):
    try:
        agent = Agent.objects.get(pk=pk, creator=request.user)
    except Agent.DoesNotExist:
        return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
    serializer = AgentCreateUpdateSerializer(agent, data=request.data, partial=True)
    serializer.is_valid(raise_exception=True)
    agent = serializer.save()
    return Response(AgentDetailSerializer(agent, context={'request': request}).data)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def agent_delete(request, pk):
    try:
        agent = Agent.objects.get(pk=pk, creator=request.user)
    except Agent.DoesNotExist:
        return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
    agent.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_agents(request):
    queryset = Agent.objects.filter(creator=request.user).select_related('category')
    serializer = AgentListSerializer(queryset, many=True, context={'request': request})
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def installed_agents(request):
    installs = AgentInstall.objects.filter(
        user=request.user, is_active=True
    ).select_related('agent', 'agent__creator', 'agent__category')
    agents = [install.agent for install in installs]
    serializer = AgentListSerializer(agents, many=True, context={'request': request})
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def install_agent(request, pk):
    try:
        agent = Agent.objects.get(pk=pk, is_published=True)
    except Agent.DoesNotExist:
        return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
    install, created = AgentInstall.objects.get_or_create(
        agent=agent, user=request.user, defaults={'is_active': True}
    )
    if not created and not install.is_active:
        install.is_active = True
        install.save()
    if created or not install.is_active:
        agent.install_count = AgentInstall.objects.filter(agent=agent, is_active=True).count()
        agent.save(update_fields=['install_count'])
    return Response({'status': 'installed'}, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def uninstall_agent(request, pk):
    try:
        install = AgentInstall.objects.get(agent_id=pk, user=request.user, is_active=True)
    except AgentInstall.DoesNotExist:
        return Response({'error': 'Not installed'}, status=status.HTTP_404_NOT_FOUND)
    install.is_active = False
    install.save()
    agent = install.agent
    agent.install_count = AgentInstall.objects.filter(agent=agent, is_active=True).count()
    agent.save(update_fields=['install_count'])
    return Response({'status': 'uninstalled'})
