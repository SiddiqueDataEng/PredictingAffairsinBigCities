from django.shortcuts import render, redirect
import pandas as pd
import pickle
import numpy as np
import os
from .models import PredictionResult

def index_func(request):
    """Main prediction view for Pakistani Affairs Analysis"""
    result = None
    probability = None
    risk_level = None
    
    if request.method == 'POST':
        try:
            # Get form data
            name = request.POST.get('name', '')
            age = int(request.POST.get('age', 0))
            yrs_married = int(request.POST.get('yrs_married', 0))
            children = int(request.POST.get('children', 0))
            education = int(request.POST.get('education', 12))
            occupation = int(request.POST.get('occupation', 1))
            rate_marriage = int(request.POST.get('rate_marriage', 3))
            religious = int(request.POST.get('religious', 2))
            city = int(request.POST.get('city', 1))
            environment = int(request.POST.get('environment', 1))
            social_media_usage = int(request.POST.get('social_media_usage', 2))
            direct_contact_freq = int(request.POST.get('direct_contact_freq', 2))
            whatsapp_frequency = int(request.POST.get('whatsapp_frequency', 2))
            facebook_activity = int(request.POST.get('facebook_activity', 2))
            instagram_usage = int(request.POST.get('instagram_usage', 2))
            work_hours_together = int(request.POST.get('work_hours_together', 4))
            
            if name and age > 0:
                # Prepare data for prediction
                input_data = prepare_prediction_data(
                    age, yrs_married, children, education, occupation,
                    rate_marriage, religious, city, environment,
                    social_media_usage, direct_contact_freq, whatsapp_frequency,
                    facebook_activity, instagram_usage, work_hours_together
                )
                
                # Make prediction
                result, probability = make_prediction(input_data)
                
                # Determine risk level
                if probability > 0.7:
                    risk_level = "Very High"
                elif probability > 0.5:
                    risk_level = "High"
                elif probability > 0.3:
                    risk_level = "Medium"
                else:
                    risk_level = "Low"
                
                # Save to database
                PredictionResult.objects.create(
                    name=name,
                    age=age,
                    yrs_married=yrs_married,
                    children=children,
                    education=education,
                    occupation=occupation,
                    rate_marriage=rate_marriage,
                    religious=religious,
                    city=city,
                    environment=environment,
                    social_media_usage=social_media_usage,
                    direct_contact_freq=direct_contact_freq,
                    whatsapp_frequency=whatsapp_frequency,
                    facebook_activity=facebook_activity,
                    instagram_usage=instagram_usage,
                    work_hours_together=work_hours_together,
                    prediction_result=result,
                    prediction_probability=probability
                )
                
        except Exception as e:
            print(f"Error in prediction: {e}")
            return redirect('homepage')
    
    context = {
        'result': result,
        'probability': probability,
        'risk_level': risk_level
    }
    
    return render(request, "index.html", context)


def prepare_prediction_data(age, yrs_married, children, education, occupation,
                          rate_marriage, religious, city, environment,
                          social_media_usage, direct_contact_freq, whatsapp_frequency,
                          facebook_activity, instagram_usage, work_hours_together):
    """Prepare input data for prediction"""
    
    # Create base dataframe
    data = {
        'age': age,
        'yrs_married': yrs_married,
        'children': children,
        'education': education,
        'occupation': occupation,
        'rate_marriage': rate_marriage,
        'religious': religious,
        'social_media_usage': social_media_usage,
        'direct_contact_freq': direct_contact_freq,
        'whatsapp_frequency': whatsapp_frequency,
        'facebook_activity': facebook_activity,
        'instagram_usage': instagram_usage,
        'work_hours_together': work_hours_together
    }
    
    # Add city dummy variables
    for i in range(1, 7):
        data[f'city_{i}'] = 1 if city == i else 0
    
    # Add environment dummy variables
    for i in range(1, 5):
        data[f'env_{i}'] = 1 if environment == i else 0
    
    return pd.DataFrame([data])


def make_prediction(input_data):
    """Make prediction using trained model"""
    try:
        # Load models (in production, these should be loaded once at startup)
        model_path = os.path.join(os.path.dirname(__file__), 'PakistaniAffairs_model.pickle')
        pca_path = os.path.join(os.path.dirname(__file__), 'PakistaniAffairs_pca.pickle')
        scaler_path = os.path.join(os.path.dirname(__file__), 'PakistaniAffairs_scaler.pickle')
        
        # For demo purposes, we'll create a simple prediction
        # In real implementation, you would load the actual trained models
        
        # Simple rule-based prediction for demo
        social_media_score = input_data['social_media_usage'].iloc[0]
        contact_score = input_data['direct_contact_freq'].iloc[0]
        work_hours = input_data['work_hours_together'].iloc[0]
        marriage_rating = input_data['rate_marriage'].iloc[0]
        
        # Calculate risk score
        risk_score = (social_media_score * 0.3 + 
                     contact_score * 0.3 + 
                     work_hours * 0.2 + 
                     (5 - marriage_rating) * 0.2) / 4
        
        # Convert to probability
        probability = min(risk_score / 4, 1.0)
        
        # Binary prediction
        prediction = 1 if probability > 0.5 else 0
        
        return prediction, probability
        
    except Exception as e:
        print(f"Error in model prediction: {e}")
        return 0, 0.0


def analytics_view(request):
    """Analytics dashboard for predictions"""
    predictions = PredictionResult.objects.all()
    
    # Calculate statistics
    total_predictions = predictions.count()
    high_risk_count = predictions.filter(prediction_result=1).count()
    
    # City-wise statistics
    city_stats = {}
    for i in range(1, 7):
        city_predictions = predictions.filter(city=i)
        city_stats[i] = {
            'total': city_predictions.count(),
            'high_risk': city_predictions.filter(prediction_result=1).count()
        }
    
    # Environment-wise statistics
    env_stats = {}
    for i in range(1, 5):
        env_predictions = predictions.filter(environment=i)
        env_stats[i] = {
            'total': env_predictions.count(),
            'high_risk': env_predictions.filter(prediction_result=1).count()
        }
    
    context = {
        'total_predictions': total_predictions,
        'high_risk_count': high_risk_count,
        'city_stats': city_stats,
        'env_stats': env_stats,
        'recent_predictions': predictions[:10]
    }
    
    return render(request, "analytics.html", context)