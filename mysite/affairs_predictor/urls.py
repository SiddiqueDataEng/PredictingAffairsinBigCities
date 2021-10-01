from django.urls import path
from .views import index_func, analytics_view

urlpatterns = [
    path('', index_func, name='homepage'),
    path('analytics/', analytics_view, name='analytics'),
]