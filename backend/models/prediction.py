from database import db
from datetime import datetime
import json

class Prediction(db.Model):
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Health Scores
    health_score = db.Column(db.Integer, nullable=False)  # 0-100
    lifestyle_score = db.Column(db.Integer, nullable=False)  # 0-100
    
    # Risk Predictions (stored as JSON)
    risks = db.Column(db.JSON)  # {"heart": "medium", "diabetes": "low", "obesity": "medium"}
    
    # Risk Percentages
    heart_disease_percentage = db.Column(db.Float)
    diabetes_percentage = db.Column(db.Float)
    obesity_percentage = db.Column(db.Float)
    stroke_percentage = db.Column(db.Float)
    hypertension_percentage = db.Column(db.Float)
    
    # AI Recommendations
    tips = db.Column(db.JSON)  # List of AI-generated tips
    
    # Weather-based risks
    weather_risks = db.Column(db.JSON)
    
    # Community comparison data
    community_comparison = db.Column(db.JSON)
    
    # Metadata
    prediction_date = db.Column(db.DateTime, default=datetime.utcnow)
    ai_model = db.Column(db.String(100))
    confidence = db.Column(db.Float)  # 0-1
    
    def to_dict(self):
        """Convert prediction to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'health_score': self.health_score,
            'lifestyle_score': self.lifestyle_score,
            'risks': self.risks or {},
            'heart_disease_percentage': self.heart_disease_percentage,
            'diabetes_percentage': self.diabetes_percentage,
            'obesity_percentage': self.obesity_percentage,
            'stroke_percentage': self.stroke_percentage,
            'hypertension_percentage': self.hypertension_percentage,
            'tips': self.tips or [],
            'weather_risks': self.weather_risks or {},
            'community_comparison': self.community_comparison or {},
            'prediction_date': self.prediction_date.isoformat() if self.prediction_date else None,
            'ai_model': self.ai_model,
            'confidence': self.confidence
        }
    
    def __repr__(self):
        return f'<Prediction {self.id} for User {self.user_id}>'
