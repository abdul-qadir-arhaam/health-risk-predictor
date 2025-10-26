# Deploy to Vercel via Website - Step by Step

## 🚀 Quick Start - Deploy via Vercel Website

This guide walks you through deploying your Health App frontend to Vercel using their website (no CLI needed).

---

## 📋 Prerequisites

1. **Vercel Account**: Sign up at [vercel.com](https://vercel.com) (free)
2. **GitHub Account**: Connect your repository
3. **Backend URL**: Deploy backend first to Railway/Render

---

## 🎯 Step-by-Step Deployment

### Part 1: Deploy Backend First

Your backend needs to be running before deploying the frontend.

#### Option A: Deploy to Railway (Easier)

1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. Click **"New Project"** → **"Deploy from GitHub repo"**
4. Select your repository
5. Railway will detect the `backend` folder automatically
6. Add these environment variables in Railway dashboard:
   ```
   SECRET_KEY=generate-random-string-here
   JWT_SECRET_KEY=another-random-string
   FLASK_ENV=production
   OPENWEATHERMAP_API_KEY=your-key-here
   OPENROUTER_API_KEY=your-key-here
   DB_TYPE=sqlite
   ```
7. Copy your Railway URL (e.g., `https://your-app.up.railway.app`)

#### Option B: Deploy to Render

1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Click **"New"** → **"Web Service"**
4. Connect your repository
5. Configure:
   - **Name**: `healthapp-backend`
   - **Root Directory**: `backend`
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
6. Add the same environment variables as above
7. Get your Render URL (e.g., `https://healthapp-backend.onrender.com`)

---

### Part 2: Deploy Frontend to Vercel (Website Method)

#### Step 1: Update Frontend Configuration

First, update `client/vercel.json` with your backend URL:

```json
{
  "version": 2,
  "buildCommand": "npm run build",
  "outputDirectory": "build",
  "devCommand": "npm start",
  "installCommand": "npm install",
  "framework": "create-react-app",
  "rewrites": [
    {
      "source": "/api/:path*",
      "destination": "https://YOUR-RAILWAY-URL.up.railway.app/api/:path*"
    }
  ]
}
```

**Replace `YOUR-RAILWAY-URL` with your actual backend URL!**

#### Step 2: Push Changes to GitHub

```bash
git add .
git commit -m "Prepare for Vercel deployment"
git push origin main
```

#### Step 3: Deploy via Vercel Website

1. **Go to Vercel Dashboard**
   - Visit [vercel.com/dashboard](https://vercel.com/dashboard)
   - Sign in with GitHub

2. **Import Project**
   - Click **"Add New Project"** button
   - Select your GitHub repository
   - Click **"Import"**

3. **Configure Project Settings**
   
   You'll see a configuration screen. Set these options:
   
   - **Project Name**: `healthapp-frontend` (or your choice)
   - **Framework Preset**: Create React App
   - **Root Directory**: `client`
   - **Build Command**: `npm run build`
   - **Output Directory**: `build`
   - **Install Command**: `npm install`

4. **Add Environment Variables**
   
   Click **"Environment Variables"** and add:
   
   ```
   Name: REACT_APP_API_URL
   Value: https://YOUR-BACKEND-URL.up.railway.app/api
   ```
   
   Or for Render:
   ```
   Name: REACT_APP_API_URL
   Value: https://YOUR-BACKEND-URL.onrender.com/api
   ```

5. **Deploy**
   - Click **"Deploy"** button
   - Wait for the build to complete (2-3 minutes)
   - Your app will be live at `https://your-app-name.vercel.app`

---

### Part 3: Update Backend CORS

Your backend needs to allow requests from Vercel. Update `backend/app.py`:

```python
CORS(app, 
     origins=[
         'http://localhost:3000',
         'https://your-app-name.vercel.app',  # Your actual Vercel URL
         'https://*.vercel.app'  # Allow all Vercel preview deployments
     ],
     methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS', 'PATCH'],
     allow_headers=['Content-Type', 'Authorization', 'X-Requested-With'],
     supports_credentials=True,
     max_age=3600)
```

Then redeploy your backend.

---

## ✅ Verification Checklist

- [ ] Backend deployed and accessible
- [ ] Backend environment variables set
- [ ] `vercel.json` updated with backend URL
- [ ] Frontend environment variable `REACT_APP_API_URL` set in Vercel
- [ ] CORS updated in backend with Vercel URL
- [ ] Changes pushed to GitHub
- [ ] Vercel deployment successful
- [ ] Test login/signup functionality
- [ ] Test all features

---

## 🌐 After Deployment

You'll get:
- **Frontend URL**: `https://your-app-name.vercel.app`
- **Backend URL**: `https://your-backend.up.railway.app` (or Render)

### Test Your Deployment

1. Visit your Vercel URL
2. Try signing up a new account
3. Login with the account
4. Test all features (dashboard, predictions, etc.)

---

## 🔧 Troubleshooting

### Build Fails on Vercel

**Error**: Build command failed

**Solution**: 
- Check Vercel build logs
- Ensure `client/package.json` has all dependencies
- Try clearing cache: Settings → Clear Cache → Redeploy

### Frontend Can't Connect to Backend

**Error**: Network errors in browser console

**Solutions**:
- Verify `REACT_APP_API_URL` is set correctly in Vercel
- Check CORS configuration in backend
- Ensure backend is running and accessible

### Environment Variables Not Working

**Error**: API calls go to localhost

**Solution**:
- Variables starting with `REACT_APP_` are required
- Redeploy after adding/updating variables
- Check variable names for typos

---

## 📝 Environment Variables Reference

### Frontend (Vercel Dashboard)
```
REACT_APP_API_URL=https://your-backend-url/api
```

### Backend (Railway/Render)
```
SECRET_KEY=random-secret
JWT_SECRET_KEY=random-jwt-secret
FLASK_ENV=production
OPENWEATHERMAP_API_KEY=your-key
OPENROUTER_API_KEY=your-key
DB_TYPE=sqlite
```

---

## 🎉 Next Steps

1. **Custom Domain** (Optional)
   - Go to Project Settings → Domains
   - Add your custom domain

2. **Automatic Deployments**
   - Every push to main branch auto-deploys
   - Preview deployments for PRs

3. **Monitoring**
   - Check Analytics in Vercel dashboard
   - Monitor Function logs

---

## 💡 Tips

- **Preview Deployments**: Every PR gets a preview URL
- **Rollback**: Easy rollback via Vercel dashboard
- **Analytics**: Free analytics included
- **Logs**: Real-time function logs available

---

## 🔗 Important Links

- Vercel Dashboard: https://vercel.com/dashboard
- Railway Dashboard: https://railway.app
- Render Dashboard: https://render.com
- Your Deployed App: Check Vercel dashboard after deployment

---

**That's it! Your app should now be live on Vercel! 🚀**

