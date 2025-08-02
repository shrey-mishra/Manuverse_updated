#!/bin/bash

echo "Starting Manuverse AI Application..."
echo

echo "Starting Flask API Bridge..."
cd api_bridge
python app.py &
API_PID=$!
cd ..

echo
echo "Starting React Frontend..."
cd frontend
npm start &
FRONTEND_PID=$!
cd ..

echo
echo "Application starting..."
echo "Frontend will be available at: http://localhost:3000"
echo "API Bridge will be available at: http://localhost:5000"
echo
echo "Press Ctrl+C to stop all servers..."

# Function to cleanup on exit
cleanup() {
    echo "Stopping servers..."
    kill $API_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    exit 0
}

# Set up signal handler
trap cleanup SIGINT SIGTERM

# Wait for user to stop
wait 