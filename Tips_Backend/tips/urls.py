from django.urls import path
from . import views

urlpatterns = [
    # Tips endpoints
    path('tips/', views.TipListCreateView.as_view(), name='tip-list-create'),
    path('tips/<int:pk>/', views.TipDetailView.as_view(), name='tip-detail'),
    
    # Stats endpoint
    path('stats/', views.health_stats, name='health-stats'),
]
