# Quick Deployment Guide for Vercel

## Two-Step Deployment Process

### Step 1: Deploy Backend to Railway

1. **Install Railway CLI** (optional but recommended)
   ```bash
   npm install -g @railway/cli
   ```

2. **Deploy to Railway**
   ```bash
   cd backend
   railway login
   railway init
   railway up
   ```

3. **Set Environment Variables in Railway Dashboard:**
   - Go to your project → Variables tab
   - Add these variables:
     ```
     SECRET_KEY=<generate-a-random-key>
     JWT_SECRET_KEY=<generate-another-random-key>
     FLASK_ENV=production
     OPENWEATHERMAP_API_KEY=<your-api-key>
     OPENROUTER_API_KEY=<your-api-key>
     CLIENT_URL=https://your-frontend.vercel.app
     ```

4. **Get your Railway URL**
   - Railway provides a public URL like: `https://your-app.railway.app`
   - Copy this URL!

### Step 2: Deploy Frontend to Vercel

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Login to Vercel**
   ```bash
   vercel login
   ```

3. **Navigate to client folder**
   ```bash
   cd client
   ```

4. **Set Environment Variable**
   ```bash
   # Replace with your Railway URL
   vercel env add REACT_APP_API_URL
   # Enter: https://your-app.railway.app/api
   ```

5. **Deploy**
   ```bash
   vercel --prod
   ```

That's it! Your app is deployed.

---

## Alternative: Deploy via GitHub

### For Backend (Railway):

1. Go to https://railway.app
2. Create new project from GitHub repo
3. Railway detects `railway.toml` in backend folder
4. Set environment variables
5. Deploy!

### For Frontend (Vercel):

1. Go to https://vercel.com
2. Import GitHub repository
3. Configure:
   - **Root Directory**: `client`
   - **Framework**: Create React App
   - **Build Command**: `npm run build`
   - **Output Directory**: `build`
4. Add Environment Variable:
   - `REACT_APP_API_URL` = `https://your-app.railway.app/api`
5. Deploy!

---

## Post-Deployment Checklist

- [ ] Update CORS in backend with Vercel URL
- [ ] Test login/signup on live site
- [ ] Test dashboard functionality
- [ ] Verify all API endpoints work
- [ ] Check that database is working

---

## Troubleshooting

### Frontend shows "Network Error"
- Check if backend URL is correct in Vercel environment variables
- Verify backend is running (check Railway logs)

### "CORS Error" in browser
- Add your Vercel URL to backend CORS origins
- Deploy backend again after updating CORS

### Authentication not working
- Clear browser local storage
- Check JWT_SECRET_KEY is set in Railway

---

## Production Environment Variables Summary

### Railway (Backend)
```
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret-key
FLASK_ENV=production
OPENWEATHERMAP_API_KEY=your-key
OPENROUTER_API_KEY=your-key
CLIENT_URL=https://your-app.vercel.app
```

### Vercel (Frontend)
```
REACT_APP_API_URL=https://your-app.railway.app/api
```

---

## URLs

- **Frontend**: `https://your-app.vercel.app`
- **Backend**: `https://your-app.railway.app`
- **Health Check**: `https://your-app.railway.app/api/health`


