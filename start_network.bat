@echo off
echo Starting Health App for Network Access...
echo.
echo Your local IP address: 192.168.68.109
echo.
echo Other devices on your network can access:
echo Frontend: http://192.168.68.109:3000
echo Backend: http://192.168.68.109:5000
echo.
echo Press Ctrl+C to stop both servers
echo.

REM Start backend
start "Backend Server" cmd /k "cd backend && python app.py"

REM Wait a moment for backend to start
timeout /t 3 /nobreak > nul

REM Start frontend with network access
start "Frontend Server" cmd /k "cd client && set REACT_APP_API_URL=http://192.168.68.109:5000/api && npm start"

echo.
echo Both servers are starting...
echo Check the opened windows for any errors.
echo.
pause
