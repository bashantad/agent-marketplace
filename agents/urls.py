from django.urls import path
from . import views

urlpatterns = [
    path('categories/', views.category_list, name='category-list'),
    path('agents/', views.agent_list, name='agent-list'),
    path('agents/create/', views.agent_create, name='agent-create'),
    path('agents/mine/', views.my_agents, name='my-agents'),
    path('agents/installed/', views.installed_agents, name='installed-agents'),
    path('agents/<int:pk>/', views.agent_detail, name='agent-detail'),
    path('agents/<int:pk>/update/', views.agent_update, name='agent-update'),
    path('agents/<int:pk>/delete/', views.agent_delete, name='agent-delete'),
    path('agents/<int:pk>/install/', views.install_agent, name='install-agent'),
    path('agents/<int:pk>/uninstall/', views.uninstall_agent, name='uninstall-agent'),
]
