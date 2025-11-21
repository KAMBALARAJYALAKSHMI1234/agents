from django.urls import path
from . import views

urlpatterns = [
    path('agents/', views.get_all_agents, name='get_all_agents'),
    path('agents/create/', views.create_agent, name='create_agent'),
    path('agents/<int:pk>/', views.get_agent_by_id, name='get_agent_by_id'),
    path('agents/<int:pk>/update/', views.update_agent, name='update_agent'),
    path('agents/<int:pk>/partial-update/', views.partial_update_agent, name='partial_update_agent'),
    path('agents/<int:pk>/delete/', views.delete_agent, name='delete_agent'),
]
