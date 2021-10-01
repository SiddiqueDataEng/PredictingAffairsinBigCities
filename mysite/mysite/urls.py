"""
URL configuration for Pakistani Affairs Prediction project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('affairs_predictor.urls')),
]