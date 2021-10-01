from django.contrib import admin
from .models import PredictionResult

@admin.register(PredictionResult)
class PredictionResultAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'city', 'environment', 'prediction_result', 'created_at']
    list_filter = ['city', 'environment', 'prediction_result', 'created_at']
    search_fields = ['name']
    readonly_fields = ['created_at']