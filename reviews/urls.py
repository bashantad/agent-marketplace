from django.urls import path
from . import views

urlpatterns = [
    path('agents/<int:agent_pk>/reviews/', views.review_list, name='review-list'),
    path('agents/<int:agent_pk>/reviews/create/', views.review_create, name='review-create'),
    path('agents/<int:agent_pk>/reviews/<int:review_pk>/delete/', views.review_delete, name='review-delete'),
]
