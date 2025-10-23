from database import db
from datetime import datetime
import json

class Report(db.Model):
    __tablename__ = 'reports'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    prediction_id = db.Column(db.Integer, db.ForeignKey('predictions.id'), nullable=True)
    
    # Report Information
    report_type = db.Column(db.String(50), nullable=False)  # health_summary, risk_assessment, lifestyle_analysis, weather_impact, community_comparison, custom
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.JSON, nullable=False)  # Report content including scores, risks, recommendations
    
    # PDF Metadata
    pdf_path = db.Column(db.String(500))
    pdf_generated = db.Column(db.Boolean, default=False)
    pdf_generated_at = db.Column(db.DateTime)
    
    # Report Metadata
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_public = db.Column(db.Boolean, default=False)
    tags = db.Column(db.JSON)  # List of tags for categorization
    
    # AI Generation Info
    ai_model = db.Column(db.String(100))
    version = db.Column(db.String(20), default='1.0')
    
    def to_dict(self):
        """Convert report to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'prediction_id': self.prediction_id,
            'report_type': self.report_type,
            'title': self.title,
            'content': self.content or {},
            'pdf_path': self.pdf_path,
            'pdf_generated': self.pdf_generated,
            'pdf_generated_at': self.pdf_generated_at.isoformat() if self.pdf_generated_at else None,
            'generated_at': self.generated_at.isoformat() if self.generated_at else None,
            'is_public': self.is_public,
            'tags': self.tags or [],
            'ai_model': self.ai_model,
            'version': self.version
        }
    
    def __repr__(self):
        return f'<Report {self.title}>'
