from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.user import User
from models.profile import Profile
from models.diet_plan import DietPlan
from datetime import datetime, date, timedelta
import os

# Import AI service
try:
    from services.ai_service import ai_service
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False
    print("Warning: AI service not available. Using mock diet plans.")

diet_bp = Blueprint('diet', __name__)

@diet_bp.route('/', methods=['POST'])
@jwt_required()
def generate_diet_plan():
    """Generate AI-powered personalized diet plan"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['goal', 'duration']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'message': f'{field} is required'}), 400
        
        goal = data['goal']
        duration = int(data['duration'])
        target_weight = data.get('target_weight')
        weight_change_per_week = data.get('weight_change_per_week')
        
        # Get user profile
        profile = Profile.query.filter_by(user_id=user_id).first()
        if not profile:
            return jsonify({'message': 'Profile not found'}), 404
        
        # Prepare data for AI analysis
        profile_dict = profile.to_dict()
        preferences = {
            'goal': goal,
            'duration': duration,
            'target_weight': target_weight,
            'weight_change_per_week': weight_change_per_week,
            'dietary_preference': data.get('dietary_preference', 'non_vegetarian'),
            'dietary_restrictions': data.get('dietary_restrictions', []),
            'allergies': data.get('allergies', []),
            'disliked_foods': data.get('disliked_foods', [])
        }
        
        # Generate diet plan using AI service or fallback to mock
        if AI_AVAILABLE and os.getenv('OPENROUTER_API_KEY'):
            try:
                ai_diet_plan = ai_service.generate_diet_plan(profile_dict, preferences)
                daily_calories = ai_diet_plan['daily_calories']
                meal_plan = ai_diet_plan['meal_plan']
                recommendations = ai_diet_plan['recommendations']
                protein_target = ai_diet_plan['daily_protein']
                carbs_target = ai_diet_plan['daily_carbs']
                fat_target = ai_diet_plan['daily_fat']
            except Exception as e:
                print(f"AI service error: {e}")
                # Fallback to mock diet plan
                daily_calories, meal_plan, recommendations, protein_target, carbs_target, fat_target = generate_mock_diet_plan(goal, preferences.get('dietary_preference', 'non_vegetarian'))
        else:
            daily_calories, meal_plan, recommendations, protein_target, carbs_target, fat_target = generate_mock_diet_plan(goal, preferences.get('dietary_preference', 'non_vegetarian'))
        
        # Calculate start and end dates
        start_date = date.today()
        end_date = start_date + timedelta(weeks=duration)
        
        # Create diet plan
        diet_plan = DietPlan(
            user_id=user_id,
            name=f"{goal.replace('_', ' ').title()} Diet Plan",
            goal=goal,
            target_weight=target_weight,
            current_weight=profile.weight,
            duration=duration,
            weight_change_per_week=weight_change_per_week,
            daily_calories=int(daily_calories),
            daily_protein=round(protein_target, 1),
            daily_carbs=round(carbs_target, 1),
            daily_fat=round(fat_target, 1),
            meal_plan=meal_plan,
            dietary_restrictions=data.get('dietary_restrictions', []),
            allergies=data.get('allergies', []),
            disliked_foods=data.get('disliked_foods', []),
            is_ai_generated=True,
            ai_prompt=f"Generate {duration}-week diet plan for {goal}",
            start_date=start_date,
            end_date=end_date,
            recommendations=recommendations
        )
        
        db.session.add(diet_plan)
        db.session.commit()
        
        return jsonify({
            'message': 'Diet plan generated successfully',
            'diet_plan': diet_plan.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Error generating diet plan', 'error': str(e)}), 500

@diet_bp.route('/', methods=['GET'])
@jwt_required()
def get_user_diet_plans():
    """Get user's diet plans"""
    try:
        user_id = get_jwt_identity()
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        diet_plans = DietPlan.query.filter_by(user_id=user_id)\
            .order_by(DietPlan.start_date.desc())\
            .paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'diet_plans': [plan.to_dict() for plan in diet_plans.items],
            'total': diet_plans.total,
            'pages': diet_plans.pages,
            'current_page': page
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Error fetching diet plans', 'error': str(e)}), 500

def generate_mock_diet_plan(goal, dietary_preference='non_vegetarian'):
    """Generate mock diet plan as fallback"""
    import random
    
    # Calculate daily caloric needs based on goal
    base_calories = 2000
    if goal == 'lose_weight':
        daily_calories = base_calories - 500
    elif goal == 'gain_weight':
        daily_calories = base_calories + 500
    else:
        daily_calories = base_calories
    
    # Generate meal options based on dietary preference
    if dietary_preference == 'vegetarian':
        meals = {
            'breakfast': ['Oatmeal with berries', 'Greek yogurt parfait', 'Avocado toast', 'Smoothie bowl', 'Tofu scramble'],
            'lunch': ['Quinoa bowl with vegetables', 'Lentil soup', 'Chickpea salad', 'Vegetable stir-fry', 'Bean burrito'],
            'dinner': ['Vegetable curry with rice', 'Stir-fried tofu with vegetables', 'Pasta with marinara', 'Lentil stew', 'Vegetable lasagna'],
            'snacks': ['Apple with almond butter', 'Greek yogurt', 'Mixed nuts', 'Carrot sticks', 'Hummus with vegetables']
        }
    else:  # non_vegetarian
        meals = {
            'breakfast': ['Oatmeal with berries', 'Greek yogurt parfait', 'Avocado toast', 'Smoothie bowl', 'Scrambled eggs'],
            'lunch': ['Grilled chicken salad', 'Quinoa bowl', 'Turkey wrap', 'Salmon with vegetables', 'Vegetable soup'],
            'dinner': ['Baked fish with rice', 'Stir-fried vegetables', 'Lean beef with sweet potato', 'Pasta with marinara', 'Grilled chicken breast'],
            'snacks': ['Apple with almond butter', 'Greek yogurt', 'Mixed nuts', 'Carrot sticks', 'Protein shake']
        }
    
    meal_plan = []
    for day in range(1, 8):
        day_plan = {
            'day': day,
            'meals': {
                'breakfast': random.choice(meals['breakfast']),
                'lunch': random.choice(meals['lunch']),
                'dinner': random.choice(meals['dinner']),
                'snacks': random.choice(meals['snacks'])
            },
            'calories': daily_calories + random.randint(-100, 100)
        }
        meal_plan.append(day_plan)
    
    # Calculate macronutrient targets
    protein_target = daily_calories * 0.25 / 4
    carbs_target = daily_calories * 0.45 / 4
    fat_target = daily_calories * 0.30 / 9
    
    recommendations = [
        "Drink plenty of water throughout the day",
        "Eat smaller, more frequent meals",
        "Include a variety of colorful vegetables",
        "Limit processed foods and added sugars",
        "Track your progress weekly"
    ]
    
    return daily_calories, meal_plan, recommendations, protein_target, carbs_target, fat_target
