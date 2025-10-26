# Deploying Health App to Vercel

This guide will help you deploy your Health App to Vercel (frontend) and Railway/Render (backend).

## Architecture

- **Frontend (Vercel)**: React app
- **Backend (Railway/Render)**: Flask API
- **Database**: SQLite or PostgreSQL (depending on your choice)

## Prerequisites

1. Vercel account (https://vercel.com)
2. Railway account (https://railway.app) OR Render account (https://render.com)
3. GitHub account (for easy deployment)

---

## Step 1: Deploy Backend First

### Option A: Deploy to Railway (Recommended)

1. **Create Railway Account**
   - Go to https://railway.app
   - Sign up with GitHub

2. **Deploy Backend**
   ```bash
   # From railway dashboard
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository
   - Railway will detect the backend folder and railway.toml
   ```

3. **Environment Variables**
   Add these in Railway dashboard:
   ```
   SECRET_KEY=your-secret-key
   JWT_SECRET_KEY=your-jwt-secret
   FLASK_ENV=production
   OPENWEATHERMAP_API_KEY=your-openweather-api-key
   OPENROUTER_API_KEY=your-openrouter-api-key
   DB_TYPE=sqlite (or mysql for production)
   ```

4. **Get Backend URL**
   - Once deployed, copy the public URL
   - Example: `https://your-app.railway.app`

### Option B: Deploy to Render

1. **Create Render Account**
   - Go to https://render.com
   - Sign up with GitHub

2. **Create New Web Service**
   - Connect your GitHub repository
   - Name: `healthapp-backend`
   - Root Directory: `backend`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
   - Environment: Python 3

3. **Environment Variables** (same as Railway)

4. **Get Backend URL**
   - Example: `https://healthapp-backend.onrender.com`

---

## Step 2: Deploy Frontend to Vercel

### Method 1: Using Vercel CLI (Recommended)

1. **Install Vercel CLI**
   ```bash
   npm i -g vercel
   ```

2. **Login to Vercel**
   ```bash
   vercel login
   ```

3. **Navigate to Client Folder**
   ```bash
   cd client
   ```

4. **Deploy**
   ```bash
   vercel
   ```
   Follow the prompts:
   - Set up and deploy? Yes
   - Which scope? (select your account)
   - Link to existing project? No
   - Project name: `healthapp-frontend` (or your choice)
   - Directory: `client`

### Method 2: Using Vercel Dashboard

1. **Import Project**
   - Go to https://vercel.com/dashboard
   - Click "Add New Project"
   - Import your GitHub repository

2. **Configure Project**
   - **Root Directory**: `client`
   - **Framework Preset**: Create React App
   - **Build Command**: `npm run build`
   - **Output Directory**: `build`
   - **Install Command**: `npm install`

3. **Environment Variables**
   Add these variables:
   ```
   REACT_APP_API_URL=https://your-backend-url.railway.app/api
   ```
   OR for Render:
   ```
   REACT_APP_API_URL=https://your-backend-url.onrender.com/api
   ```

4. **Deploy**
   - Click "Deploy"
   - Wait for build to complete

---

## Step 3: Update API URLs

### Update Backend CORS

Edit `backend/app.py` and update the CORS origins:

```python
CORS(app, 
     origins=[
         'http://localhost:3000',
         'https://your-frontend.vercel.app',  # Add your Vercel URL
         'https://*.vercel.app'  # Allow all Vercel preview deployments
     ],
     methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS', 'PATCH'],
     allow_headers=['Content-Type', 'Authorization', 'X-Requested-With'],
     supports_credentials=True,
     max_age=3600)
```

### Update Frontend .env for Production

Create a `.env.production` file in the `client` folder:

```bash
REACT_APP_API_URL=https://your-backend-url.railway.app/api
```

Or create separate environment files:
- `.env.local` - for local development
- `.env.production` - for production build

---

## Step 4: Update vercel.json

Update the rewrite rule in `client/vercel.json` with your actual backend URL:

```json
{
  "rewrites": [
    {
      "source": "/api/:path*",
      "destination": "https://your-backend-url.railway.app/api/:path*"
    }
  ]
}
```

**Note**: This is optional - the API calls will go directly to your backend URL.

---

## Step 5: Database Setup (Optional)

For production, consider using PostgreSQL instead of SQLite:

1. **Add PostgreSQL to Railway/Render**
   - In Railway: Add PostgreSQL service
   - In Render: Add PostgreSQL database

2. **Update Environment Variables**
   ```
   DB_TYPE=mysql (or postgresql)
   DB_HOST=your-db-host
   DB_USER=your-db-user
   DB_PASS=your-db-password
   DB_NAME=your-db-name
   ```

3. **Update Database URI in app.py** (if needed)

---

## Step 6: Final Configuration

### Update client/src/services/api.js

Make sure the API URL uses environment variables:

```javascript
const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL || 'http://localhost:5000/api',
  headers: {
    'Content-Type': 'application/json',
  },
});
```

This is already configured correctly!

---

## Step 7: Deploy and Test

1. **Commit and Push Changes**
   ```bash
   git add .
   git commit -m "Prepare for deployment"
   git push
   ```

2. **Verify Deployment**
   - Check Vercel dashboard for frontend URL
   - Test login/signup functionality
   - Test API endpoints

---

## Quick Deployment Checklist

- [ ] Backend deployed to Railway/Render
- [ ] Backend environment variables set
- [ ] Backend URL obtained
- [ ] CORS updated with Vercel URL
- [ ] Frontend deployed to Vercel
- [ ] Frontend environment variables set
- [ ] API URLs updated in code
- [ ] Database configured (if using PostgreSQL)
- [ ] Test login/signup
- [ ] Test all features

---

## Troubleshooting

### Frontend can't connect to backend
- Check CORS configuration in backend
- Verify environment variable `REACT_APP_API_URL` is set correctly
- Check backend logs for errors

### Build fails on Vercel
- Check build logs in Vercel dashboard
- Ensure all dependencies are in package.json
- Verify React Scripts version compatibility

### Authentication not working
- Verify JWT_SECRET_KEY is set in backend
- Check token storage in browser DevTools
- Verify API routes are working

---

## Environment Variables Reference

### Backend (Railway/Render)
```
SECRET_KEY
JWT_SECRET_KEY
FLASK_ENV=production
OPENWEATHERMAP_API_KEY
OPENROUTER_API_KEY
DB_TYPE
DB_HOST
DB_USER
DB_PASS
DB_NAME
PORT
```

### Frontend (Vercel)
```
REACT_APP_API_URL=https://your-backend-url.railway.app/api
```

---

## URLs After Deployment

- **Frontend**: https://your-app.vercel.app
- **Backend**: https://your-app.railway.app
- **Health Check**: https://your-app.railway.app/api/health

---

## Next Steps

1. Set up custom domain (optional)
2. Configure SSL certificates (automatic on Vercel/Railway)
3. Set up monitoring and logging
4. Configure CI/CD for automatic deployments
5. Add analytics (optional)


