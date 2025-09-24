#!/bin/bash

echo "Starting SMS Spam Detection App..."
echo

echo "Installing Python dependencies..."
pip install -r requirements.txt
echo

echo "Installing Node.js dependencies..."
npm install
echo

echo "Starting Flask backend server..."
python server.py &
BACKEND_PID=$!

echo "Waiting for backend to start..."
sleep 3

echo "Starting React frontend..."
npm start &
FRONTEND_PID=$!

echo
echo "Both servers are running:"
echo "Backend: http://localhost:5000"
echo "Frontend: http://localhost:3000"
echo
echo "Press Ctrl+C to stop both servers"

# Function to cleanup background processes
cleanup() {
    echo "Stopping servers..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    exit
}

# Set trap to cleanup on script exit
trap cleanup INT TERM

# Wait for user to stop
wait