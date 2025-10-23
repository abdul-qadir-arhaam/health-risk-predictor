from database import db
from datetime import datetime

class LabResult(db.Model):
    __tablename__ = 'lab_results'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Lab Values
    cholesterol = db.Column(db.Float)  # mg/dL
    hdl_cholesterol = db.Column(db.Float)  # mg/dL
    ldl_cholesterol = db.Column(db.Float)  # mg/dL
    glucose = db.Column(db.Float)  # mg/dL
    hba1c = db.Column(db.Float)  # percentage
    oxygen_level = db.Column(db.Float)  # percentage
    systolic_bp = db.Column(db.Integer)  # mmHg
    diastolic_bp = db.Column(db.Integer)  # mmHg
    heart_rate = db.Column(db.Integer)  # bpm
    body_fat_percentage = db.Column(db.Float)  # percentage
    muscle_mass = db.Column(db.Float)  # kg
    bone_density = db.Column(db.Float)
    
    # Additional Health Metrics
    stress_level = db.Column(db.String(20))  # low, moderate, high, very_high
    energy_level = db.Column(db.String(20))  # low, moderate, high, very_high
    sleep_quality = db.Column(db.String(20))  # poor, fair, good, excellent
    sleep_duration = db.Column(db.Float)  # hours
    
    # Metadata
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow)
    notes = db.Column(db.Text)
    
    def to_dict(self):
        """Convert lab result to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'cholesterol': self.cholesterol,
            'hdl_cholesterol': self.hdl_cholesterol,
            'ldl_cholesterol': self.ldl_cholesterol,
            'glucose': self.glucose,
            'hba1c': self.hba1c,
            'oxygen_level': self.oxygen_level,
            'systolic_bp': self.systolic_bp,
            'diastolic_bp': self.diastolic_bp,
            'heart_rate': self.heart_rate,
            'body_fat_percentage': self.body_fat_percentage,
            'muscle_mass': self.muscle_mass,
            'bone_density': self.bone_density,
            'stress_level': self.stress_level,
            'energy_level': self.energy_level,
            'sleep_quality': self.sleep_quality,
            'sleep_duration': self.sleep_duration,
            'recorded_at': self.recorded_at.isoformat() if self.recorded_at else None,
            'notes': self.notes
        }
    
    def __repr__(self):
        return f'<LabResult {self.id} for User {self.user_id}>'