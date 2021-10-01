from django.db import models

class PredictionResult(models.Model):
    """Model to store prediction results for analysis"""
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    yrs_married = models.IntegerField()
    children = models.IntegerField()
    education = models.IntegerField()
    occupation = models.IntegerField()
    rate_marriage = models.IntegerField()
    religious = models.IntegerField()
    city = models.IntegerField()
    environment = models.IntegerField()
    social_media_usage = models.IntegerField()
    direct_contact_freq = models.IntegerField()
    whatsapp_frequency = models.IntegerField()
    facebook_activity = models.IntegerField()
    instagram_usage = models.IntegerField()
    work_hours_together = models.IntegerField()
    prediction_result = models.IntegerField()
    prediction_probability = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.prediction_result}"
    
    class Meta:
        ordering = ['-created_at']