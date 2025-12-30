@echo off
echo Starting StoryViz Web Application...

REM Start Backend
echo Starting Backend...
start cmd /k "cd backend && python main.py"

REM Start Frontend
echo Starting Frontend...
start cmd /k "cd frontend && npm install && npm run dev"

echo.
echo ========================================
echo StoryViz is starting!
echo.
echo Backend API : http://localhost:8000
echo Frontend UI : http://localhost:5173
echo ========================================
echo.
echo Please wait for the servers to start...
pause
