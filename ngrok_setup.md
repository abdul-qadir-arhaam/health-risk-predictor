# Install ngrok (if not already installed)
# Download from: https://ngrok.com/download

# After installing ngrok, run these commands:

# Terminal 1: Start your backend
# cd backend
# python app.py

# Terminal 2: Start your frontend
# cd client
# set REACT_APP_API_URL=http://localhost:5000/api
# npm start

# Terminal 3: Expose backend to internet
# ngrok http 5000

# Terminal 4: Expose frontend to internet
# ngrok http 3000

# Copy the ngrok URLs (like https://abc123.ngrok.io) and share them!
