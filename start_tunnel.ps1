Write-Host "Starting Health App with Localtunnel..." -ForegroundColor Green
Write-Host ""

# Start backend tunnel
Write-Host "Creating backend tunnel..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "lt --port 5000 --subdomain healthapp-backend-sahil"

# Wait a moment
Start-Sleep -Seconds 2

# Start frontend tunnel  
Write-Host "Creating frontend tunnel..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "lt --port 3000 --subdomain healthapp-frontend-sahil"

Write-Host ""
Write-Host "🌐 Your Health App is now accessible on the internet!" -ForegroundColor Green
Write-Host ""
Write-Host "Frontend URL: https://healthapp-frontend-sahil.loca.lt" -ForegroundColor Yellow
Write-Host "Backend URL: https://healthapp-backend-sahil.loca.lt" -ForegroundColor Yellow
Write-Host ""
Write-Host "📱 Access from any device:" -ForegroundColor Cyan
Write-Host "1. Open browser on mobile/tablet" -ForegroundColor White
Write-Host "2. Go to: https://healthapp-frontend-sahil.loca.lt" -ForegroundColor White
Write-Host "3. Accept the localtunnel warning page" -ForegroundColor White
Write-Host "4. Your Health App will load!" -ForegroundColor White
Write-Host ""
Write-Host "⚠️ Note: You may need to update the frontend API URL to use the tunneled backend" -ForegroundColor Red
Write-Host ""
Write-Host "Press any key to continue..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")


