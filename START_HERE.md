# Health App - Start Here 🚀

Welcome! This guide will help you get started with the Health App, whether you want to run it locally or deploy it to production.

---

## 📋 What You Need

- Node.js (for frontend)
- Python 3.8+ (for backend)
- Git (for version control)

---

## 🎯 Quick Start Options

### Option 1: Run Locally (Recommended for Development)

**Time: 2 minutes**

```bash
# Just run this PowerShell script:
.\start_app.ps1
```

This starts:
- ✅ Backend on http://localhost:5000
- ✅ Frontend on http://localhost:3000

**Test Login:**
- Email: `test@example.com`
- Password: `password123`

---

### Option 2: Deploy to Production (Vercel + Railway)

**Time: 10 minutes**

1. **Deploy Backend to Railway**
   ```bash
   cd backend
   railway login
   railway init
   railway up
   ```

2. **Deploy Frontend to Vercel**
   ```bash
   cd client
   vercel login
   vercel
   ```

See [QUICK_DEPLOY.md](./QUICK_DEPLOY.md) for detailed instructions.

---

## 📚 Documentation

### For Local Development:
- 📄 [LOCAL_SETUP.md](./LOCAL_SETUP.md) - Complete local setup guide
- 🔧 [start_app.ps1](./start_app.ps1) - Quick start script

### For Production Deployment:
- 📄 [QUICK_DEPLOY.md](./QUICK_DEPLOY.md) - Fast 2-step deployment
- 📄 [VERCEL_DEPLOYMENT.md](./VERCEL_DEPLOYMENT.md) - Complete deployment guide
- 📄 [DEPLOY_README.md](./DEPLOY_README.md) - Deployment overview

### For Docker (Optional):
- 📄 [docker-compose.yml](./docker-compose.yml) - Docker configuration
- 📄 [deployment_guide.md](./deployment_guide.md) - Docker deployment

---

## 🏗️ Project Structure

```
heathapp_v2/
├── client/              # React Frontend (deploy to Vercel)
│   ├── src/
│   ├── public/
│   └── package.json
├── backend/             # Flask Backend (deploy to Railway)
│   ├── routes/
│   ├── models/
│   ├── app.py
│   └── requirements.txt
├── start_app.ps1       # Quick start script
└── vercel.json         # Vercel configuration
```

---

## 🎓 Learning Path

### Step 1: Run Locally
```bash
.\start_app.ps1
```
Visit http://localhost:3000

### Step 2: Explore the Code
- Frontend: `client/src/`
- Backend: `backend/routes/`
- Database: `backend/instance/healthapp.db`

### Step 3: Deploy to Production
See [QUICK_DEPLOY.md](./QUICK_DEPLOY.md)

---

## 🔑 Test Credentials

**Already set up in the database:**
- Email: `test@example.com`
- Password: `password123`

Or:
- Email: `testuser@example.com`  
- Password: `password123`

---

## 🐛 Troubleshooting

### Backend won't start?
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Frontend won't start?
```bash
cd client
npm install
npm start
```

### Can't login?
- Check if backend is running on port 5000
- Clear browser local storage
- Use test credentials above

### Port already in use?
- Backend: Change port in `backend/app.py` or use different port
- Frontend: React will try 3001, 3002, etc. automatically

---

## 📊 Architecture Overview

```
┌─────────────────────────────────────┐
│   Frontend (React)                   │
│   - Vercel (Production)             │
│   - localhost:3000 (Development)    │
└────────────┬────────────────────────┘
             │ API Calls
             │
┌────────────▼────────────────────────┐
│   Backend (Flask)                   │
│   - Railway (Production)             │
│   - localhost:5000 (Development)     │
│                                      │
│   ┌──────────────────────────────┐  │
│   │ SQLite Database              │  │
│   │ (Production can use          │  │
│   │  PostgreSQL)                │  │
│   └──────────────────────────────┘  │
└─────────────────────────────────────┘
```

---

## 🚀 Next Steps

1. **Run locally**: `.\start_app.ps1`
2. **Explore features**: Login, signup, dashboard, predictions
3. **Review code**: Understand the structure
4. **Deploy**: Follow [QUICK_DEPLOY.md](./QUICK_DEPLOY.md)
5. **Share**: Deploy and share your app!

---

## 💡 Pro Tips

- **Local Development**: Use the test credentials to speed up testing
- **Production**: Always set strong secrets in environment variables
- **Database**: SQLite for local dev, PostgreSQL for production
- **CORS**: Keep backend CORS origins updated with your frontend URL
- **Environment Variables**: Never commit .env files to Git

---

## 📞 Need Help?

1. Check the troubleshooting section above
2. Review the detailed guides in the Documentation section
3. Check logs in:
   - Backend: Terminal where `python app.py` is running
   - Frontend: Browser Developer Tools (F12) → Console

---

## ✅ Ready to Go!

Choose your path:
- 🏠 [Run Locally](./LOCAL_SETUP.md) - Start developing
- 🚀 [Deploy to Production](./QUICK_DEPLOY.md) - Go live!

**Happy Coding! 🎉**


