# AI-Powered Health Application

A comprehensive full-stack health application with AI-powered predictions, weather-based risk analysis, recipe generation, and personalized diet planning.

## 🚀 Features

### Core Features
- **User Authentication**: Secure JWT-based login/signup system
- **Health Profile Management**: Complete user profile with lifestyle and lab data
- **AI Health Predictions**: Risk assessment for heart disease, diabetes, obesity, etc.
- **Weather-Based Health Risks**: Real-time weather analysis affecting health
- **Community Comparison**: Compare health scores with anonymized community data
- **AI Recipe Generator**: Generate healthy recipes from available ingredients
- **AI Diet Plan Generator**: Personalized meal plans based on health goals
- **PDF Report Generation**: Downloadable health reports with comprehensive analysis
- **Prediction History**: Track health trends over time with interactive charts

### Technical Features
- **Responsive Design**: Mobile-friendly UI with Tailwind CSS
- **Real-time Data**: Live weather integration and health monitoring
- **Interactive Charts**: Health score trends and community comparisons
- **Secure API**: Protected routes with JWT authentication
- **Database Integration**: MySQL with SQLAlchemy ORM
- **AI Integration**: OpenAI-compatible API for intelligent features

## 🛠️ Tech Stack

### Backend
- **Flask**: Python web framework
- **SQLAlchemy**: Database ORM
- **JWT**: Authentication system
- **MySQL**: Database
- **ReportLab**: PDF generation
- **OpenWeatherMap API**: Weather data
- **AI APIs**: OpenAI/Hugging Face for predictions

### Frontend
- **React**: Frontend framework
- **Tailwind CSS**: Styling
- **Chart.js**: Data visualization
- **React Router**: Navigation
- **Axios**: API communication

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- MySQL 8.0+
- Git

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd health-app-v2
```

### 2. Backend Setup

#### Install Python Dependencies
```bash
cd server
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

#### Database Setup
1. Create MySQL database:
```sql
CREATE DATABASE healthapp;
```

2. Update environment variables in `server/.env`:
```env
SECRET_KEY=your_secret_key_here
JWT_SECRET_KEY=your_jwt_secret_key_here
DB_HOST=localhost
DB_USER=root
DB_PASS=yourpassword
DB_NAME=healthapp
OPENWEATHERMAP_API_KEY=your_openweathermap_api_key
AI_API_URL=https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium
AI_API_KEY=your_ai_api_key
CLIENT_URL=http://localhost:3000
```

#### Run Backend Server
```bash
cd server
python app.py
```
Server will run on `http://localhost:5000`

### 3. Frontend Setup

#### Install Node Dependencies
```bash
cd client
npm install
```

#### Run Frontend Development Server
```bash
npm start
```
Frontend will run on `http://localhost:3000`

## 🔧 API Endpoints

### Authentication
- `POST /api/auth/signup` - User registration
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user
- `POST /api/auth/logout` - User logout

### Profile Management
- `GET /api/profile` - Get user profile
- `PUT /api/profile` - Update profile
- `POST /api/profile/labs` - Add lab results
- `GET /api/profile/labs` - Get lab history

### Health Predictions
- `POST /api/predict` - Generate health prediction
- `GET /api/predict/history` - Get prediction history
- `GET /api/predict/latest` - Get latest prediction
- `GET /api/predict/:id` - Get specific prediction

### Weather & Community
- `GET /api/weather` - Get weather health risks
- `POST /api/weather/location` - Update location
- `GET /api/community` - Get community comparison

### AI Features
- `POST /api/recipe` - Generate AI recipe
- `GET /api/recipe` - Get user recipes
- `POST /api/diet` - Generate diet plan
- `GET /api/diet` - Get diet plans

### Reports
- `POST /api/reports/:prediction_id` - Generate report
- `GET /api/reports` - Get user reports
- `GET /api/reports/:id/download` - Download PDF

## 🗄️ Database Schema

### Tables
- **users**: User authentication and basic info
- **profiles**: Extended user profile and lifestyle data
- **lab_results**: Medical test results and health metrics
- **predictions**: AI-generated health predictions
- **recipes**: AI-generated and user recipes
- **diet_plans**: Personalized diet plans
- **reports**: Generated health reports

## 🎨 UI Components

### Pages
- **Dashboard**: Health overview with charts and quick actions
- **Profile**: Personal information and lab data management
- **Recipes**: AI recipe generation and management
- **Diet Plan**: Personalized diet plan creation
- **Reports**: Health report viewing and download

### Components
- **Charts**: Health trends, community comparison, score visualization
- **Forms**: Profile updates, lab data entry, recipe generation
- **Modals**: Recipe details, diet plan view, report preview
- **Navigation**: Sidebar navigation and responsive header

## 🔐 Security Features

- JWT-based authentication
- Password hashing with Werkzeug
- Protected API routes
- Input validation and sanitization
- CORS configuration
- Rate limiting

## 📱 Responsive Design

- Mobile-first approach
- Tailwind CSS for styling
- Responsive grid layouts
- Touch-friendly interactions
- Optimized for all screen sizes

## 🚀 Deployment

### Backend Deployment
1. Set up production database
2. Configure environment variables
3. Use production WSGI server (Gunicorn)
4. Set up reverse proxy (Nginx)

### Frontend Deployment
1. Build production bundle: `npm run build`
2. Serve static files with web server
3. Configure API endpoints for production

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the documentation
- Review the API endpoints

## 🔮 Future Enhancements

- Real-time health monitoring
- Integration with fitness trackers
- Advanced AI models for predictions
- Social features and health challenges
- Telemedicine integration
- Multi-language support

---

**Note**: This application uses mock AI responses when API keys are not configured. For production use, ensure proper API keys are set up for OpenAI/Hugging Face integration.


