from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.user import User
from models.profile import Profile
from models.lab_result import LabResult
from models.prediction import Prediction
from datetime import datetime
import os

# Import AI service
try:
    from services.ai_service import ai_service
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False
    print("Warning: AI service not available. Using mock predictions.")

predict_bp = Blueprint('predict', __name__)

@predict_bp.route('/', methods=['POST'])
@jwt_required()
def predict_health():
    """Generate AI health prediction"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        # Get user profile
        profile = Profile.query.filter_by(user_id=user_id).first()
        if not profile or not profile.is_complete:
            return jsonify({'message': 'Complete your profile first'}), 400
        
        # Get latest lab results (optional)
        lab_results = LabResult.query.filter_by(user_id=user_id)\
            .order_by(LabResult.recorded_at.desc()).first()
        
        # Prepare data for AI analysis
        profile_dict = profile.to_dict()
        lab_dict = lab_results.to_dict() if lab_results else None
        
        # Generate prediction using AI service or fallback to mock
        if AI_AVAILABLE and os.getenv('OPENROUTER_API_KEY'):
            try:
                prediction_result = ai_service.generate_health_prediction(profile_dict, lab_dict)
            except Exception as e:
                print(f"AI service error: {e}")
                # Fallback to mock prediction
                prediction_result = generate_mock_prediction()
        else:
            prediction_result = generate_mock_prediction()
        
        # Save prediction to database
        prediction = Prediction(
            user_id=user_id,
            health_score=prediction_result['health_score'],
            lifestyle_score=prediction_result['lifestyle_score'],
            risks=prediction_result['risks'],
            heart_disease_percentage=prediction_result.get('heart_disease_percentage'),
            diabetes_percentage=prediction_result.get('diabetes_percentage'),
            obesity_percentage=prediction_result.get('obesity_percentage'),
            tips=prediction_result['tips'],
            ai_model=prediction_result.get('ai_model'),
            confidence=prediction_result.get('confidence')
        )
        
        db.session.add(prediction)
        db.session.commit()
        
        return jsonify({
            'message': 'Health prediction generated successfully',
            'prediction': prediction.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Error generating prediction', 'error': str(e)}), 500

@predict_bp.route('/history', methods=['GET'])
@jwt_required()
def get_prediction_history():
    """Get user's prediction history"""
    try:
        user_id = int(get_jwt_identity())
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        predictions = Prediction.query.filter_by(user_id=user_id)\
            .order_by(Prediction.prediction_date.desc())\
            .paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'predictions': [pred.to_dict() for pred in predictions.items],
            'total': predictions.total,
            'pages': predictions.pages,
            'current_page': page
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Error fetching prediction history', 'error': str(e)}), 500

@predict_bp.route('/latest', methods=['GET'])
@jwt_required()
def get_latest_prediction():
    """Get user's latest prediction"""
    try:
        user_id = int(get_jwt_identity())
        
        prediction = Prediction.query.filter_by(user_id=user_id)\
            .order_by(Prediction.prediction_date.desc()).first()
        
        if not prediction:
            return jsonify({'message': 'No predictions found'}), 404
        
        return jsonify({
            'prediction': prediction.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Error fetching latest prediction', 'error': str(e)}), 500

def generate_mock_prediction():
    """Generate mock prediction as fallback"""
    import random
    return {
        'health_score': random.randint(60, 95),
        'lifestyle_score': random.randint(55, 90),
        'risks': {
            'heart': random.choice(['low', 'medium', 'high']),
            'diabetes': random.choice(['low', 'medium', 'high']),
            'obesity': random.choice(['low', 'medium', 'high'])
        },
        'heart_disease_percentage': random.uniform(5, 35),
        'diabetes_percentage': random.uniform(3, 25),
        'obesity_percentage': random.uniform(8, 40),
        'tips': [
            "Maintain a balanced diet with plenty of fruits and vegetables",
            "Engage in regular physical activity for at least 30 minutes daily",
            "Get 7-9 hours of quality sleep each night",
            "Stay hydrated by drinking 8 glasses of water daily",
            "Manage stress through meditation or relaxation techniques"
        ],
        'ai_model': 'mock_model_v1.0',
        'confidence': random.uniform(0.7, 0.95)
    }
