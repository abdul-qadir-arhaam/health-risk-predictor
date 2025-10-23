from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.user import User
from models.recipe import Recipe
from datetime import datetime
import os

# Import AI service
try:
    from services.ai_service import ai_service
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False
    print("Warning: AI service not available. Using mock recipes.")

recipe_bp = Blueprint('recipe', __name__)

@recipe_bp.route('/', methods=['POST'])
@jwt_required()
def generate_recipe():
    """Generate AI recipe based on available ingredients"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        # Validate required fields
        if not data.get('ingredients') or not isinstance(data['ingredients'], list):
            return jsonify({'message': 'Ingredients list is required'}), 400
        
        if len(data['ingredients']) == 0:
            return jsonify({'message': 'At least one ingredient is required'}), 400
        
        # Prepare preferences
        preferences = {
            'meal_type': data.get('meal_type', 'any'),
            'difficulty': data.get('difficulty', 'any'),
            'servings': data.get('servings', '2-4'),
            'dietary_restrictions': data.get('dietary_restrictions', [])
        }
        
        # Generate recipe using AI service or fallback to mock
        if AI_AVAILABLE and os.getenv('OPENROUTER_API_KEY'):
            try:
                ai_recipe = ai_service.generate_recipe(data['ingredients'], preferences)
                title = ai_recipe['title']
                description = ai_recipe['description']
                ingredients = ai_recipe['ingredients']
                steps = ai_recipe['instructions']
                prep_time = ai_recipe['prep_time']
                cook_time = ai_recipe['cook_time']
                servings = ai_recipe['servings']
                difficulty = ai_recipe['difficulty']
                meal_type = ai_recipe['meal_type']
                nutrition = ai_recipe['nutrition']
                health_tags = ai_recipe['health_tags']
            except Exception as e:
                print(f"AI service error: {e}")
                # Fallback to mock recipe
                title, description, ingredients, steps, prep_time, cook_time, servings, difficulty, meal_type, nutrition, health_tags = generate_mock_recipe(data['ingredients'])
        else:
            title, description, ingredients, steps, prep_time, cook_time, servings, difficulty, meal_type, nutrition, health_tags = generate_mock_recipe(data['ingredients'])
        
        # Create recipe
        recipe = Recipe(
            user_id=user_id,
            title=title,
            description=description,
            ingredients=ingredients,
            instructions=steps,
            prep_time=prep_time,
            cook_time=cook_time,
            servings=servings,
            difficulty=difficulty,
            meal_type=meal_type,
            calories=nutrition['calories'],
            protein=nutrition['protein'],
            carbohydrates=nutrition['carbohydrates'],
            fat=nutrition['fat'],
            fiber=nutrition['fiber'],
            sugar=nutrition['sugar'],
            sodium=nutrition['sodium'],
            health_tags=health_tags,
            is_ai_generated=True,
            ai_prompt=f"Generate recipe with ingredients: {', '.join(data['ingredients'])}"
        )
        
        db.session.add(recipe)
        db.session.commit()
        
        return jsonify({
            'message': 'Recipe generated successfully',
            'recipe': recipe.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Error generating recipe', 'error': str(e)}), 500

@recipe_bp.route('/', methods=['GET'])
@jwt_required()
def get_user_recipes():
    """Get user's saved recipes"""
    try:
        user_id = get_jwt_identity()
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        recipes = Recipe.query.filter_by(user_id=user_id)\
            .order_by(Recipe.created_at.desc())\
            .paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'recipes': [recipe.to_dict() for recipe in recipes.items],
            'total': recipes.total,
            'pages': recipes.pages,
            'current_page': page
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Error fetching recipes', 'error': str(e)}), 500

def generate_mock_recipe(ingredients):
    """Generate mock recipe as fallback"""
    import random
    
    recipe_titles = [
        "Healthy Veggie Stir Fry",
        "Nutritious Grain Bowl",
        "Fresh Garden Salad",
        "Protein-Packed Smoothie",
        "Wholesome Soup"
    ]
    
    title = random.choice(recipe_titles)
    description = f"A healthy and delicious recipe using {', '.join(ingredients[:3])} and more fresh ingredients."
    
    # Generate cooking steps
    steps = [
        f"Wash and prepare {ingredients[0] if ingredients else 'vegetables'}",
        "Heat oil in a pan over medium heat",
        "Add ingredients and cook for 5-7 minutes",
        "Season with salt, pepper, and herbs",
        "Serve hot and enjoy!"
    ]
    
    # Generate nutritional info
    nutrition = {
        'calories': random.randint(150, 400),
        'protein': round(random.uniform(8, 25), 1),
        'carbohydrates': round(random.uniform(15, 45), 1),
        'fat': round(random.uniform(5, 15), 1),
        'fiber': round(random.uniform(3, 8), 1),
        'sugar': round(random.uniform(2, 12), 1),
        'sodium': random.randint(200, 800)
    }
    
    ingredients_list = [{'name': ing, 'quantity': '1 cup', 'unit': 'pieces'} for ing in ingredients]
    health_tags = ['healthy', 'nutritious', 'balanced']
    
    return (title, description, ingredients_list, steps, 
            random.randint(10, 30), random.randint(15, 45), 
            random.randint(2, 6), random.choice(['easy', 'medium']), 
            random.choice(['lunch', 'dinner']), nutrition, health_tags)
