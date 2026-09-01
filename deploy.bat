@echo off
REM Quick deployment script for Windows

echo 🔐 Secure Password Generator - Quick Deploy
echo ==========================================

REM Check if git is available
git --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Git is not installed. Please install git first.
    pause
    exit /b 1
)

REM Run tests first
echo 🧪 Running tests...
python quick_test.py

if errorlevel 1 (
    echo ❌ Tests failed. Please fix issues before deploying.
    pause
    exit /b 1
)

echo.
echo ✅ All tests passed!
echo.

REM Check if we're in a git repository
if not exist ".git" (
    echo 📁 Initializing git repository...
    git init
    git branch -M main
    
    echo 📝 Please add your GitHub repository URL:
    set /p repo_url="Repository URL (https://github.com/username/repo.git): "
    git remote add origin %repo_url%
)

REM Stage and commit files
echo 📦 Staging files...
git add .

echo 💾 Committing changes...
git commit -m "Add web deployment support with Flask - Add Flask web application (app.py) - Add responsive web interface (templates/index.html) - Add deployment configurations for multiple platforms - Add comprehensive deployment guide (DEPLOYMENT.md) - Add CI/CD workflow (.github/workflows/ci.yml) - Add Docker support (Dockerfile, .dockerignore) - Add platform-specific configs (Procfile, render.yaml, vercel.json) - Update requirements.txt for web dependencies - Add deployment testing scripts - Maintain backward compatibility with desktop app Ready for deployment on: Render, Heroku, Vercel, Railway, AWS, Google Cloud, Azure, DigitalOcean"

REM Push to remote
echo 🚀 Pushing to GitHub...
git push -u origin main

echo.
echo 🎉 Deployment files pushed to GitHub!
echo.
echo 🌐 Choose your deployment platform:
echo.
echo 1. 🟢 RENDER (Recommended - Free tier available^)
echo    → Go to https://render.com
echo    → Connect your GitHub repository  
echo    → Render will auto-detect the configuration!
echo.
echo 2. 🟣 HEROKU
echo    → Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli
echo    → Run: heroku create your-app-name
echo    → Run: git push heroku main
echo.
echo 3. ⚫ VERCEL
echo    → Install Vercel CLI: npm i -g vercel
echo    → Run: vercel --prod
echo    → Or deploy from https://vercel.com
echo.
echo 4. 🔵 RAILWAY
echo    → Go to https://railway.app
echo    → Connect your GitHub repository
echo    → Deploy automatically!
echo.
echo 📖 For more platforms, see DEPLOYMENT.md
echo.
echo ✨ Your Secure Password Generator is ready to go live!
pause