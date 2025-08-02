@echo off
echo Starting Manuverse AI Application...
echo.

echo Starting Flask API Bridge...
cd api_bridge
start "Flask API" python app.py
cd ..

echo.
echo Starting React Frontend...
cd frontend
start "React Frontend" npm start
cd ..

echo.
echo Application starting...
echo Frontend will be available at: http://localhost:3000
echo API Bridge will be available at: http://localhost:5000
echo.
echo Press any key to exit...
pause > nul 