from database import db
from datetime import datetime, date

class Profile(db.Model):
    __tablename__ = 'profiles'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    
    # Basic Information
    gender = db.Column(db.String(10))  # male, female, other
    date_of_birth = db.Column(db.Date)
    weight = db.Column(db.Float)  # in kg
    height = db.Column(db.Float)  # in cm
    
    # Lifestyle Information
    activity_level = db.Column(db.String(20))  # sedentary, lightly_active, moderately_active, very_active, extremely_active
    diet_type = db.Column(db.String(20))  # omnivore, vegetarian, vegan, keto, paleo, mediterranean, other
    sleep_pattern = db.Column(db.String(20))  # poor, fair, good, excellent
    smoking_habit = db.Column(db.String(20))  # never, former, current
    drinking_habit = db.Column(db.String(20))  # never, occasional, moderate, heavy
    
    # Location Information
    city = db.Column(db.String(100))
    country = db.Column(db.String(100))
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_complete = db.Column(db.Boolean, default=False)
    
    def get_age(self):
        """Calculate age from date of birth"""
        if not self.date_of_birth:
            return None
        today = date.today()
        return today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
    
    def get_bmi(self):
        """Calculate BMI"""
        if not self.weight or not self.height:
            return None
        height_m = self.height / 100
        return round(self.weight / (height_m ** 2), 1)
    
    def to_dict(self):
        """Convert profile to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'gender': self.gender,
            'date_of_birth': self.date_of_birth.isoformat() if self.date_of_birth else None,
            'age': self.get_age(),
            'weight': self.weight,
            'height': self.height,
            'bmi': self.get_bmi(),
            'activity_level': self.activity_level,
            'diet_type': self.diet_type,
            'sleep_pattern': self.sleep_pattern,
            'smoking_habit': self.smoking_habit,
            'drinking_habit': self.drinking_habit,
            'city': self.city,
            'country': self.country,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'is_complete': self.is_complete
        }
    
    def __repr__(self):
        return f'<Profile {self.user_id}>'
