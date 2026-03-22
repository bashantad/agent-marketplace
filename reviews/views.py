from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from agents.models import Agent
from .models import AgentReview
from .serializers import AgentReviewSerializer, AgentReviewCreateSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def review_list(request, agent_pk):
    try:
        Agent.objects.get(pk=agent_pk)
    except Agent.DoesNotExist:
        return Response({'error': 'Agent not found'}, status=status.HTTP_404_NOT_FOUND)
    reviews = AgentReview.objects.filter(agent_id=agent_pk).select_related('user')
    serializer = AgentReviewSerializer(reviews, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def review_create(request, agent_pk):
    try:
        agent = Agent.objects.get(pk=agent_pk)
    except Agent.DoesNotExist:
        return Response({'error': 'Agent not found'}, status=status.HTTP_404_NOT_FOUND)

    serializer = AgentReviewCreateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    review, created = AgentReview.objects.update_or_create(
        agent=agent,
        user=request.user,
        defaults=serializer.validated_data,
    )
    resp_status = status.HTTP_201_CREATED if created else status.HTTP_200_OK
    return Response(AgentReviewSerializer(review).data, status=resp_status)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def review_delete(request, agent_pk, review_pk):
    try:
        review = AgentReview.objects.get(pk=review_pk, agent_id=agent_pk, user=request.user)
    except AgentReview.DoesNotExist:
        return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
    review.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
