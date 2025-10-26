from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy
from datetime import timedelta, datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Disable automatic trailing slash redirects to prevent CORS issues
app.url_map.strict_slashes = False

# Configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here')
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'jwt-secret-string')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=7)

# Database configuration - Use SQLite for testing if MySQL not available
db_type = os.getenv('DB_TYPE', 'sqlite')
if db_type == 'sqlite':
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///healthapp.db'
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = (
        f"mysql+pymysql://{os.getenv('DB_USER', 'root')}:"
        f"{os.getenv('DB_PASS', '')}@"
        f"{os.getenv('DB_HOST', 'localhost')}/"
        f"{os.getenv('DB_NAME', 'healthapp')}"
    )
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
from database import db
db.init_app(app)
jwt = JWTManager(app)

# JWT configuration - simplified

# CORS configuration - Comprehensive setup for development and production
# Note: For production, set CLIENT_URL environment variable with specific Vercel URL
CORS(app, 
     origins=[
         'http://localhost:3000', 'http://127.0.0.1:3000', 
         'http://localhost:3001', 'http://127.0.0.1:3001', 
         'http://localhost:3002', 'http://127.0.0.1:3002', 
         'http://192.168.68.109:3000', 'http://192.168.68.109:3001', 
         'http://192.168.56.1:3000', 'http://192.168.56.1:3001',
         # Production domains - add your specific Vercel URL via CLIENT_URL env var
         # Example: 'https://your-app-name.vercel.app'
         os.getenv('CLIENT_URL', '')
     ],
     methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS', 'PATCH'],
     allow_headers=['Content-Type', 'Authorization', 'X-Requested-With'],
     supports_credentials=True,
     max_age=3600)

# Import routes (models will be imported by routes when needed)
from routes.auth import auth_bp
from routes.profile import profile_bp
from routes.predict import predict_bp
from routes.weather import weather_bp
from routes.community import community_bp
from routes.recipe import recipe_bp
from routes.diet import diet_bp
from routes.reports import reports_bp
from routes.food_recommendations import food_recommendations_bp

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(profile_bp, url_prefix='/api/profile')
app.register_blueprint(predict_bp, url_prefix='/api/predict')
app.register_blueprint(weather_bp, url_prefix='/api/weather')
app.register_blueprint(community_bp, url_prefix='/api/community')
app.register_blueprint(recipe_bp, url_prefix='/api/recipe')
app.register_blueprint(diet_bp, url_prefix='/api/diet')
app.register_blueprint(reports_bp, url_prefix='/api/reports')
app.register_blueprint(food_recommendations_bp, url_prefix='/api/food-recommendations')

# Health check endpoint
@app.route('/api/health', methods=['GET', 'OPTIONS'])
def health_check():
    if request.method == 'OPTIONS':
        return '', 200
    return jsonify({
        'status': 'OK',
        'message': 'Health App API is running',
        'timestamp': datetime.utcnow().isoformat()
    })

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'message': 'Route not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return jsonify({'message': 'Internal server error'}), 500

# Create database tables
def create_tables():
    with app.app_context():
        db.create_all()
        print("Database tables created successfully")

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    
    # Get port from environment variable (for Railway/Heroku)
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV') != 'production'
    
    app.run(debug=debug, host='0.0.0.0', port=port)
