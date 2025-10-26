Write-Host "Starting Health App for Network Access (Firewall-Friendly)..." -ForegroundColor Green
Write-Host ""
Write-Host "Your local IP address: 192.168.68.109" -ForegroundColor Yellow
Write-Host ""
Write-Host "IMPORTANT: If mobile access doesn't work, Windows Firewall is blocking connections." -ForegroundColor Red
Write-Host "Solutions:" -ForegroundColor Cyan
Write-Host "1. Run PowerShell as Administrator and run: netsh advfirewall firewall add rule name='Node.js Server' dir=in action=allow protocol=TCP localport=3000" -ForegroundColor White
Write-Host "2. Or temporarily disable Windows Firewall for testing" -ForegroundColor White
Write-Host ""
Write-Host "Access URLs:" -ForegroundColor Green
Write-Host "Frontend: http://192.168.68.109:3000" -ForegroundColor White
Write-Host "Backend: http://192.168.68.109:5000" -ForegroundColor White
Write-Host ""

# Start backend
Write-Host "Starting Backend Server..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD\backend'; python app.py"

# Wait for backend to start
Start-Sleep -Seconds 5

# Start frontend with explicit host binding
Write-Host "Starting Frontend Server..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD\client'; `$env:REACT_APP_API_URL='http://192.168.68.109:5000/api'; `$env:HOST='0.0.0.0'; npm start"

Write-Host ""
Write-Host "Both servers are starting..." -ForegroundColor Green
Write-Host "Check the opened windows for any errors." -ForegroundColor Yellow
Write-Host ""
Write-Host "Press any key to continue..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

