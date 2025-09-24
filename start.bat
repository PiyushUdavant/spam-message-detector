@echo off
echo Starting SMS Spam Detection App...
echo.

echo Installing Python dependencies...
python -m pip install -r requirements.txt
echo.

echo Installing Node.js dependencies...
call npm install
echo.

echo Starting Flask backend server...
start "Flask Backend" cmd /k "python server.py"

timeout /t 3 /nobreak >nul

echo Starting React frontend...
start "React Frontend" cmd /k "npm start"

echo.
echo Both servers are starting...
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
pause