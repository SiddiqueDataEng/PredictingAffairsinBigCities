from django.test import TestCase
from django.urls import reverse
from .models import PredictionResult

class AffairsPredictorTestCase(TestCase):
    def test_homepage_view(self):
        """Test that homepage loads correctly"""
        response = self.client.get(reverse('homepage'))
        self.assertEqual(response.status_code, 200)
    
    def test_prediction_creation(self):
        """Test prediction model creation"""
        prediction = PredictionResult.objects.create(
            name="Test User",
            age=30,
            yrs_married=5,
            children=1,
            education=16,
            occupation=2,
            rate_marriage=3,
            religious=2,
            city=1,
            environment=1,
            social_media_usage=3,
            direct_contact_freq=2,
            whatsapp_frequency=3,
            facebook_activity=2,
            instagram_usage=3,
            work_hours_together=5,
            prediction_result=0,
            prediction_probability=0.3
        )
        self.assertEqual(prediction.name, "Test User")
        self.assertEqual(prediction.age, 30)