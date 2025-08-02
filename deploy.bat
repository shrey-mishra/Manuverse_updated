@echo off
echo 🚀 Deploying ManuVerse.AI to Vercel...

REM Check if Vercel CLI is installed
vercel --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Vercel CLI not found. Installing...
    npm install -g vercel
)

REM Check if user is logged in
vercel whoami >nul 2>&1
if errorlevel 1 (
    echo 🔐 Please login to Vercel...
    vercel login
)

echo 📦 Deploying frontend...
vercel --prod

echo ✅ Deployment complete!
echo 🌐 Your app should be live at the URL provided above
echo.
echo 📝 Next steps:
echo 1. Set up environment variables in Vercel dashboard
echo 2. Deploy backend separately if needed
echo 3. Test all functionality
echo.
echo 📖 See DEPLOYMENT.md for detailed instructions
pause 