# Free Cloud Hosting Options for Health App

## 1. Railway (Recommended - Easy)
- Frontend: Connect GitHub repo, auto-deploy
- Backend: Connect GitHub repo, auto-deploy
- Database: PostgreSQL addon
- Cost: Free tier available

## 2. Render
- Frontend: Static site deployment
- Backend: Web service deployment
- Database: PostgreSQL addon
- Cost: Free tier available

## 3. Vercel (Frontend) + Railway (Backend)
- Frontend: Vercel for React app
- Backend: Railway for Flask API
- Cost: Both have free tiers

## 4. Netlify (Frontend) + Heroku (Backend)
- Frontend: Netlify for static hosting
- Backend: Heroku for API
- Cost: Free tiers available

## Setup Steps for Railway:
1. Go to railway.app
2. Sign up with GitHub
3. Create new project
4. Connect your GitHub repository
5. Deploy both frontend and backend
6. Add PostgreSQL database
7. Set environment variables
8. Your app will be live on the internet!

## Environment Variables Needed:
- OPENROUTER_API_KEY (for AI features)
- OPENWEATHERMAP_API_KEY (for weather)
- SECRET_KEY (for JWT)
- JWT_SECRET_KEY (for authentication)
- DATABASE_URL (auto-provided by Railway)
