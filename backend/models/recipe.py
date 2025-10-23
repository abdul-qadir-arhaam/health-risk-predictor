from database import db
from datetime import datetime
import json

class Recipe(db.Model):
    __tablename__ = 'recipes'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Recipe Information
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    ingredients = db.Column(db.JSON, nullable=False)  # List of ingredients with quantities
    instructions = db.Column(db.JSON, nullable=False)  # List of cooking steps
    
    # Recipe Details
    prep_time = db.Column(db.Integer)  # minutes
    cook_time = db.Column(db.Integer)  # minutes
    servings = db.Column(db.Integer, default=1)
    difficulty = db.Column(db.String(20))  # easy, medium, hard
    cuisine = db.Column(db.String(50))
    meal_type = db.Column(db.String(20))  # breakfast, lunch, dinner, snack, dessert
    
    # Nutritional Information
    calories = db.Column(db.Float)
    protein = db.Column(db.Float)  # grams
    carbohydrates = db.Column(db.Float)  # grams
    fat = db.Column(db.Float)  # grams
    fiber = db.Column(db.Float)  # grams
    sugar = db.Column(db.Float)  # grams
    sodium = db.Column(db.Float)  # mg
    
    # Health Attributes
    is_healthy = db.Column(db.Boolean, default=True)
    health_tags = db.Column(db.JSON)  # List of health-related tags
    
    # AI Generation Metadata
    is_ai_generated = db.Column(db.Boolean, default=False)
    ai_prompt = db.Column(db.Text)
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_favorite = db.Column(db.Boolean, default=False)
    rating = db.Column(db.Float)  # 1-5
    
    def to_dict(self):
        """Convert recipe to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'title': self.title,
            'description': self.description,
            'ingredients': self.ingredients or [],
            'instructions': self.instructions or [],
            'prep_time': self.prep_time,
            'cook_time': self.cook_time,
            'servings': self.servings,
            'difficulty': self.difficulty,
            'cuisine': self.cuisine,
            'meal_type': self.meal_type,
            'calories': self.calories,
            'protein': self.protein,
            'carbohydrates': self.carbohydrates,
            'fat': self.fat,
            'fiber': self.fiber,
            'sugar': self.sugar,
            'sodium': self.sodium,
            'is_healthy': self.is_healthy,
            'health_tags': self.health_tags or [],
            'is_ai_generated': self.is_ai_generated,
            'ai_prompt': self.ai_prompt,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'is_favorite': self.is_favorite,
            'rating': self.rating
        }
    
    def __repr__(self):
        return f'<Recipe {self.title}>'
