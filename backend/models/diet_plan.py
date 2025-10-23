from database import db
from datetime import datetime, date

class DietPlan(db.Model):
    __tablename__ = 'diet_plans'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Plan Information
    name = db.Column(db.String(200), nullable=False)
    goal = db.Column(db.String(50), nullable=False)  # lose_weight, gain_weight, maintain_weight, build_muscle, improve_health
    target_weight = db.Column(db.Float)  # kg
    current_weight = db.Column(db.Float)  # kg
    duration = db.Column(db.Integer, nullable=False)  # weeks
    weight_change_per_week = db.Column(db.Float)  # kg per week
    
    # Daily Nutritional Targets
    daily_calories = db.Column(db.Integer, nullable=False)
    daily_protein = db.Column(db.Float, nullable=False)  # grams
    daily_carbs = db.Column(db.Float, nullable=False)  # grams
    daily_fat = db.Column(db.Float, nullable=False)  # grams
    daily_fiber = db.Column(db.Float)  # grams
    
    # Meal Plan Structure
    meal_plan = db.Column(db.JSON, nullable=False)  # Weekly meal plan with recipes and nutritional breakdown
    
    # Restrictions and Preferences
    dietary_restrictions = db.Column(db.JSON)  # List of dietary restrictions
    allergies = db.Column(db.JSON)  # List of food allergies
    disliked_foods = db.Column(db.JSON)  # List of disliked foods
    
    # AI Generation Metadata
    is_ai_generated = db.Column(db.Boolean, default=False)
    ai_prompt = db.Column(db.Text)
    
    # Plan Status
    status = db.Column(db.String(20), default='active')  # active, completed, paused, cancelled
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date)
    
    # Progress Tracking
    current_week = db.Column(db.Integer, default=1)
    progress_notes = db.Column(db.JSON)  # Weekly progress notes and adjustments
    
    # Recommendations
    recommendations = db.Column(db.JSON)  # AI-generated recommendations
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert diet plan to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'goal': self.goal,
            'target_weight': self.target_weight,
            'current_weight': self.current_weight,
            'duration': self.duration,
            'weight_change_per_week': self.weight_change_per_week,
            'daily_calories': self.daily_calories,
            'daily_protein': self.daily_protein,
            'daily_carbs': self.daily_carbs,
            'daily_fat': self.daily_fat,
            'daily_fiber': self.daily_fiber,
            'meal_plan': self.meal_plan or [],
            'dietary_restrictions': self.dietary_restrictions or [],
            'allergies': self.allergies or [],
            'disliked_foods': self.disliked_foods or [],
            'is_ai_generated': self.is_ai_generated,
            'ai_prompt': self.ai_prompt,
            'status': self.status,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'current_week': self.current_week,
            'progress_notes': self.progress_notes or [],
            'recommendations': self.recommendations or [],
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def __repr__(self):
        return f'<DietPlan {self.name}>'
