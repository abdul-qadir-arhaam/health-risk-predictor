Write-Host "Starting Health App for Network Access..." -ForegroundColor Green
Write-Host ""
Write-Host "Your local IP address: 192.168.68.109" -ForegroundColor Yellow
Write-Host ""
Write-Host "Other devices on your network can access:" -ForegroundColor Cyan
Write-Host "Frontend: http://192.168.68.109:3000" -ForegroundColor White
Write-Host "Backend: http://192.168.68.109:5000" -ForegroundColor White
Write-Host ""
Write-Host "Press Ctrl+C to stop both servers" -ForegroundColor Red
Write-Host ""

# Start backend in new window
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD\backend'; python app.py"

# Wait for backend to start
Start-Sleep -Seconds 3

# Start frontend in new window
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD\client'; `$env:REACT_APP_API_URL='http://192.168.68.109:5000/api'; npm start"

Write-Host ""
Write-Host "Both servers are starting in separate windows..." -ForegroundColor Green
Write-Host "Check the opened windows for any errors." -ForegroundColor Yellow
Write-Host ""
Write-Host "Press any key to continue..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
