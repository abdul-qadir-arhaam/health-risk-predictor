# Local Development Setup

This guide will help you run the Health App locally without any tunneling services.

## Prerequisites

- Python 3.8+ installed
- Node.js and npm installed
- Backend database (SQLite by default)

## Quick Start

### Option 1: Using the Start Script (Recommended)

Simply run:
```powershell
.\start_app.ps1
```

This will start both backend and frontend servers in separate windows.

### Option 2: Manual Start

**Backend (Terminal 1):**
```powershell
cd backend
python app.py
```
Backend will run on: `http://localhost:5000`

**Frontend (Terminal 2):**
```powershell
cd client
npm start
```
Frontend will run on: `http://localhost:3000`

## Configuration

### Backend Configuration
- Backend runs on port **5000** by default
- Database: SQLite (healthapp.db in the backend/instance folder)
- CORS is configured to allow requests from localhost:3000

### Frontend Configuration
- Frontend runs on port **3000** by default
- API URL is set to `http://localhost:5000/api` in the `.env` file
- If port 3000 is busy, React will automatically use 3001 or 3002

## Test Credentials

You can use these test accounts to login:
- **Email:** test@example.com
- **Password:** password123

Or:
- **Email:** testuser@example.com
- **Password:** password123

## URLs

After starting both servers:
- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:5000/api
- **Health Check:** http://localhost:5000/api/health

## Troubleshooting

### Port Already in Use
If port 3000 is busy, React will automatically try 3001 or 3002. Check the terminal output for the actual port.

### Backend Won't Start
1. Check if Python is installed: `python --version`
2. Install dependencies: `cd backend && pip install -r requirements.txt`
3. Check if port 5000 is already in use

### Frontend Won't Connect to Backend
1. Verify `.env` file exists in the `client` folder
2. Check `.env` contains: `REACT_APP_API_URL=http://localhost:5000/api`
3. Restart the frontend server after changing `.env`

## Database

The app uses SQLite by default for local development. The database file is located at:
`backend/instance/healthapp.db`

To reset the database:
1. Delete `backend/instance/healthapp.db`
2. Restart the backend server

## Development Features

- Hot reload for both frontend (React) and backend (Flask debug mode)
- CORS enabled for localhost development
- JWT authentication for API access


