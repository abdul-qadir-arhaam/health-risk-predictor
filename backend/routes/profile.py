from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.user import User
from models.profile import Profile
from models.lab_result import LabResult
from datetime import datetime, date

profile_bp = Blueprint('profile', __name__)

@profile_bp.route('/', methods=['GET', 'OPTIONS'])
@jwt_required()
def get_profile():
    """Get user profile and lab data"""
    if request.method == 'OPTIONS':
        return '', 200
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        profile = Profile.query.filter_by(user_id=user_id).first()
        lab_results = LabResult.query.filter_by(user_id=user_id).order_by(LabResult.recorded_at.desc()).first()
        
        response_data = {
            'user': user.to_dict(),
            'profile': profile.to_dict() if profile else None,
            'latest_lab_results': lab_results.to_dict() if lab_results else None
        }
        
        return jsonify(response_data), 200
        
    except Exception as e:
        return jsonify({'message': 'Error fetching profile', 'error': str(e)}), 500

@profile_bp.route('/', methods=['PUT', 'OPTIONS'])
@jwt_required()
def update_profile():
    """Update user profile"""
    if request.method == 'OPTIONS':
        return '', 200
    try:
        user_id = int(get_jwt_identity())
        data = request.get_json()
        
        # Clean data - convert empty strings to None for proper database handling
        cleaned_data = {}
        for key, value in data.items():
            if value == "" or value == "":
                cleaned_data[key] = None
            else:
                # Convert date string to date object for SQLite compatibility
                if key == 'date_of_birth' and isinstance(value, str):
                    try:
                        cleaned_data[key] = datetime.strptime(value, '%Y-%m-%d').date()
                    except ValueError:
                        cleaned_data[key] = None
                else:
                    cleaned_data[key] = value
        
        # Get or create profile
        profile = Profile.query.filter_by(user_id=user_id).first()
        if not profile:
            profile = Profile(user_id=user_id)
            db.session.add(profile)
        
        # Update profile fields
        profile_fields = [
            'gender', 'date_of_birth', 'weight', 'height', 'activity_level',
            'diet_type', 'sleep_pattern', 'smoking_habit', 'drinking_habit',
            'city', 'country', 'latitude', 'longitude'
        ]
        
        for field in profile_fields:
            if field in cleaned_data:
                setattr(profile, field, cleaned_data[field])
        
        # Check if profile is complete
        required_fields = ['gender', 'date_of_birth', 'weight', 'height', 'activity_level']
        profile.is_complete = all(getattr(profile, field) is not None and getattr(profile, field) != "" for field in required_fields)
        
        profile.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'message': 'Profile updated successfully',
            'profile': profile.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Error updating profile', 'error': str(e)}), 500

@profile_bp.route('/labs', methods=['POST', 'OPTIONS'])
@jwt_required()
def add_lab_results():
    """Add lab results"""
    if request.method == 'OPTIONS':
        return '', 200
    try:
        user_id = int(get_jwt_identity())
        data = request.get_json()
        
        # Create new lab result
        lab_result = LabResult(user_id=user_id)
        
        # Update lab result fields
        lab_fields = [
            'cholesterol', 'hdl_cholesterol', 'ldl_cholesterol', 'glucose', 'hba1c',
            'oxygen_level', 'systolic_bp', 'diastolic_bp', 'heart_rate',
            'body_fat_percentage', 'muscle_mass', 'bone_density', 'stress_level',
            'energy_level', 'sleep_quality', 'sleep_duration', 'notes'
        ]
        
        for field in lab_fields:
            if field in data:
                setattr(lab_result, field, data[field])
        
        db.session.add(lab_result)
        db.session.commit()
        
        return jsonify({
            'message': 'Lab results added successfully',
            'lab_result': lab_result.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Error adding lab results', 'error': str(e)}), 500

@profile_bp.route('/labs', methods=['GET'])
@jwt_required()
def get_lab_history():
    """Get lab results history"""
    try:
        user_id = int(get_jwt_identity())
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        lab_results = LabResult.query.filter_by(user_id=user_id)\
            .order_by(LabResult.recorded_at.desc())\
            .paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'lab_results': [lab.to_dict() for lab in lab_results.items],
            'total': lab_results.total,
            'pages': lab_results.pages,
            'current_page': page
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Error fetching lab history', 'error': str(e)}), 500
