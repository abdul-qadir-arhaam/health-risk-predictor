# Restart Health App with CORS Fix
Write-Host "Restarting Health App with CORS fix..." -ForegroundColor Green

# Get the current directory
$projectRoot = Get-Location
Write-Host "Project root: $projectRoot" -ForegroundColor Yellow

# Kill any existing processes on ports 3000, 3002, and 5000
Write-Host "Stopping existing servers..." -ForegroundColor Cyan
try {
    Get-Process -Name "node" -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -like "*3000*" -or $_.MainWindowTitle -like "*3002*" } | Stop-Process -Force
    Get-Process -Name "python" -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -like "*app.py*" } | Stop-Process -Force
} catch {
    Write-Host "No existing processes to stop" -ForegroundColor Yellow
}

# Wait a moment
Start-Sleep -Seconds 2

# Start Backend Server
Write-Host "Starting Backend Server..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$projectRoot\backend'; Write-Host 'Backend Server Starting...' -ForegroundColor Green; python app.py"

# Wait 3 seconds for backend to start
Start-Sleep -Seconds 3

# Start Frontend Server
Write-Host "Starting Frontend Server..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$projectRoot\client'; Write-Host 'Frontend Server Starting...' -ForegroundColor Green; `$env:REACT_APP_API_URL='http://localhost:5000/api'; npm start"

Write-Host ""
Write-Host "Both servers are starting in separate windows..." -ForegroundColor Green
Write-Host "Backend: http://localhost:5000" -ForegroundColor White
Write-Host "Frontend: http://localhost:3000 (or 3002 if 3000 is busy)" -ForegroundColor White
Write-Host ""
Write-Host "CORS has been updated to allow ports 3000 and 3002" -ForegroundColor Yellow
Write-Host ""
Write-Host "Press any key to continue..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
