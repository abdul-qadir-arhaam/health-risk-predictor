# Health App Deployment Guide

This guide covers deploying the Health App to production.

## Quick Start

### Deploy Backend → Deploy Frontend → Update CORS → Done!

---

## Full Guides

- **[VERCEL_DEPLOYMENT.md](./VERCEL_DEPLOYMENT.md)** - Complete deployment guide with all options
- **[QUICK_DEPLOY.md](./QUICK_DEPLOY.md)** - Quick 2-step deployment process
- **[LOCAL_SETUP.md](./LOCAL_SETUP.md)** - Local development setup

---

## Architecture

```
┌─────────────────────────────────────────┐
│     Frontend (Vercel)                   │
│     https://your-app.vercel.app         │
│     React + TailwindCSS                 │
└──────────────┬──────────────────────────┘
               │ API Calls
               │ (CORS allowed)
┌──────────────▼──────────────────────────┐
│     Backend (Railway/Render)           │
│     https://your-app.railway.app        │
│     Flask + SQLite/PostgreSQL          │
└─────────────────────────────────────────┘
```

---

## Deployment Options

### Frontend
✅ **Vercel** (Recommended) - Free, Fast, Automatic SSL
- Perfect for React apps
- Automatic deployments from GitHub
- Built-in CDN

### Backend
✅ **Railway** (Recommended) - Easy, Free tier available
- Automatic deployments
- Built-in database support
- Easy environment variable management

🔄 **Render** (Alternative) - Free tier available
- Similar to Railway
- Good alternative if Railway has issues

---

## Quick Deployment (5 minutes)

```bash
# 1. Deploy Backend to Railway
cd backend
railway init
railway up

# 2. Get your Railway URL
# Example: https://healthapp.railway.app

# 3. Deploy Frontend to Vercel
cd ../client
vercel
# Follow prompts and add environment variable:
# REACT_APP_API_URL = https://your-backend.railway.app/api

# 4. Get your Vercel URL
# Example: https://healthapp.vercel.app

# 5. Update CORS in backend
# Add Vercel URL to backend CORS origins
railway redeploy
```

---

## Environment Variables

### For Railway (Backend)
```env
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here
FLASK_ENV=production
OPENWEATHERMAP_API_KEY=your-weather-api-key
OPENROUTER_API_KEY=your-openrouter-api-key
CLIENT_URL=https://your-app.vercel.app
```

### For Vercel (Frontend)
```env
REACT_APP_API_URL=https://your-backend.railway.app/api
```

---

## Post-Deployment

1. ✅ Test login: https://your-app.vercel.app/login
2. ✅ Test signup functionality
3. ✅ Complete profile setup
4. ✅ Generate health prediction
5. ✅ Check all features

---

## Support

- Backend logs: Railway/Render dashboard
- Frontend logs: Vercel dashboard
- Check browser console for errors
- Test API with: `curl https://your-backend.railway.app/api/health`

---

## Common Issues

### ❌ Frontend can't connect to backend
**Solution**: Check REACT_APP_API_URL environment variable in Vercel

### ❌ CORS errors
**Solution**: Add Vercel URL to backend CORS origins and redeploy

### ❌ Authentication fails
**Solution**: Verify JWT_SECRET_KEY is set in Railway

### ❌ Database issues
**Solution**: Check Railway/Render logs for database errors

---

## Production Checklist

- [ ] Backend deployed to Railway/Render
- [ ] Frontend deployed to Vercel
- [ ] Environment variables configured
- [ ] CORS configured correctly
- [ ] Custom domain configured (optional)
- [ ] SSL certificates active (automatic)
- [ ] Database backups enabled (if using PostgreSQL)
- [ ] Monitoring and logging set up
- [ ] Test all features in production
- [ ] Share your app URL!

---

## Need Help?

Refer to the detailed guides:
- For detailed Vercel deployment: See `VERCEL_DEPLOYMENT.md`
- For quick deployment: See `QUICK_DEPLOY.md`
- For local development: See `LOCAL_SETUP.md`


