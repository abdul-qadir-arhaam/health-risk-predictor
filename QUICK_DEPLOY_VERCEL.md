# 🚀 Quick Deploy to Vercel - 5 Steps

## Prerequisites
- [ ] GitHub account
- [ ] Vercel account (sign up at vercel.com)
- [ ] Backend deployed to Railway or Render

---

## Step 1: Deploy Backend
👉 Go to [railway.app](https://railway.app)
1. Sign up with GitHub
2. Click **"New Project"**
3. Select **"Deploy from GitHub repo"**
4. Choose your repository
5. Add environment variables:
   ```
   SECRET_KEY=any-random-string
   JWT_SECRET_KEY=another-random-string
   FLASK_ENV=production
   OPENWEATHERMAP_API_KEY=your-key
   OPENROUTER_API_KEY=your-key
   DB_TYPE=sqlite
   ```
6. Copy your Railway URL (e.g., `https://your-app.up.railway.app`)

---

## Step 2: Update vercel.json
Edit `client/vercel.json` and replace backend URL:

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

---

## Step 3: Push to GitHub
```bash
git add .
git commit -m "Ready for Vercel deployment"
git push origin main
```

---

## Step 4: Deploy on Vercel Website
1. Go to [vercel.com/dashboard](https://vercel.com/dashboard)
2. Click **"Add New Project"**
3. Import your GitHub repository
4. Configure:
   - **Project Name**: `healthapp-frontend`
   - **Framework Preset**: Create React App
   - **Root Directory**: `client`
   - **Build Command**: `npm run build`
   - **Output Directory**: `build`
5. Add environment variable:
   ```
   Name: REACT_APP_API_URL
   Value: https://YOUR-RAILWAY-URL.up.railway.app/api
   ```
6. Click **"Deploy"**

---

## Step 5: Update Backend CORS
Add environment variable to your Railway dashboard:

```
CLIENT_URL=https://your-app-name.vercel.app
```

Then redeploy backend.

---

## ✅ That's It!

Your app is now live at:
- Frontend: `https://your-app-name.vercel.app`
- Backend: `https://your-app.up.railway.app`

---

## Troubleshooting

**Build fails?**
- Check Vercel build logs
- Ensure all files are committed to GitHub

**API calls fail?**
- Verify `REACT_APP_API_URL` is set in Vercel
- Check Railway backend is running
- Update `CLIENT_URL` in Railway environment variables

---

**See `DEPLOY_VERCEL_WEBSITE.md` for detailed instructions!**

