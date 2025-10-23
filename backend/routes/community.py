from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.user import User
from models.profile import Profile
from models.prediction import Prediction

community_bp = Blueprint('community', __name__)

@community_bp.route('/', methods=['GET'])
@jwt_required()
def get_community_comparison():
    """Get community comparison data for user"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        # Get user's latest prediction
        user_prediction = Prediction.query.filter_by(user_id=user_id)\
            .order_by(Prediction.prediction_date.desc()).first()
        
        if not user_prediction:
            return jsonify({'message': 'No predictions found for user'}), 404
        
        # Mock community comparison data
        community_data = {
            'overall': {
                'avg_health_score': 75,
                'avg_lifestyle_score': 70,
                'total_users': 1000,
                'better_than_percentage': 65
            },
            'age_group': {
                'avg_health_score': 78,
                'avg_lifestyle_score': 72,
                'total_users': 100,
                'better_than_percentage': 60,
                'age_range': '25-35'
            },
            'location': {
                'avg_health_score': 76,
                'avg_lifestyle_score': 71,
                'total_users': 50,
                'better_than_percentage': 70,
                'location': 'Test City, Test Country'
            }
        }
        
        return jsonify({
            'user_scores': {
                'health_score': user_prediction.health_score,
                'lifestyle_score': user_prediction.lifestyle_score
            },
            'community_comparison': community_data
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Error fetching community comparison', 'error': str(e)}), 500
