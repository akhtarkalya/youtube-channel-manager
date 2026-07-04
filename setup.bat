@echo off
REM YouTube Channel Manager Pro - Setup Script for Windows

echo.
echo 🎬 YouTube Channel Manager Pro - Setup Script for Windows
echo ============================================================
echo.

REM Check Python
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.9+
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version') do echo ✅ Python found: %%i
echo.

REM Check Node.js
echo Checking Node.js installation...
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js not found. Please install Node.js 16+
    exit /b 1
)
for /f "tokens=*" %%i in ('node --version') do echo ✅ Node.js found: %%i
echo.

REM Check Docker
echo Checking Docker installation...
docker --version >nul 2>&1
if errorlevel 0 (
    for /f "tokens=*" %%i in ('docker --version') do echo ✅ Docker found: %%i
    echo.
    set /p USE_DOCKER="Do you want to use Docker? (y/n): "
    if /i "%USE_DOCKER%"=="y" goto docker_setup
)

echo.
echo 💻 Setting up for local development...
echo.

REM Backend setup
echo 📦 Setting up backend...
cd backend

REM Check if venv exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate venv
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing Python dependencies...
pip install -r requirements.txt

REM Create .env file
if not exist ".env" (
    echo.
    echo 📝 Creating .env file...
    set /p YOUTUBE_API_KEY="Enter your YouTube API Key: "
    
    (
        echo YOUTUBE_API_KEY=%YOUTUBE_API_KEY%
        echo YOUTUBE_ANALYTICS_API_KEY=
        echo DATABASE_URL=sqlite:///./youtube_manager.db
        echo DEBUG=True
    ) > .env
    echo ✅ .env file created
)

REM Start backend
echo.
echo 🚀 Starting backend server...
echo Backend running at http://localhost:8000
echo.
start cmd /k "cd backend && python app.py"

REM Frontend setup
cd ..\frontend
echo.
echo 📦 Setting up frontend...

if not exist "node_modules" (
    echo Installing Node dependencies...
    call npm install
)

REM Start frontend
echo.
echo 🚀 Starting frontend server...
echo Frontend running at http://localhost:3000
echo.
call npm start

goto end

:docker_setup
echo.
echo 🐳 Setting up with Docker...

REM Create .env file
if not exist "backend\.env" (
    echo.
    echo 📝 Creating .env file...
    set /p YOUTUBE_API_KEY="Enter your YouTube API Key: "
    
    (
        echo YOUTUBE_API_KEY=%YOUTUBE_API_KEY%
        echo YOUTUBE_ANALYTICS_API_KEY=
        echo DATABASE_URL=sqlite:///./youtube_manager.db
        echo DEBUG=True
    ) > backend\.env
    echo ✅ .env file created
)

echo.
echo 🏗️  Building Docker containers...
docker-compose up --build

:end
echo.
echo ✅ Setup complete!
echo.
echo 🎯 Next steps:
echo 1. Get your YouTube API key from Google Cloud Console
echo 2. Add it to the .env file
echo 3. Visit http://localhost:3000
echo 4. Enter your channel statistics
echo 5. Start monetizing!
echo.
pause
