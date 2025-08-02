# 🚀 Quick Deploy to Vercel

## Option 1: One-Click Deploy (Recommended)

1. **Click the button below to deploy directly to Vercel:**
   [![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/your-username/ManuVerse_Updated_UI)

2. **Or use the deployment script:**
   ```bash
   # Windows
   deploy.bat
   
   # Mac/Linux
   ./deploy.sh
   ```

## Option 2: Manual Deploy

### Step 1: Install Vercel CLI
```bash
npm install -g vercel
```

### Step 2: Login to Vercel
```bash
vercel login
```

### Step 3: Deploy Frontend
```bash
vercel --prod
```

### Step 4: Deploy Backend
```bash
cd api_bridge
vercel --prod
```

### Step 5: Set Environment Variables
1. Go to Vercel Dashboard
2. Select your frontend project
3. Go to Settings → Environment Variables
4. Add: `REACT_APP_API_URL` = `https://your-backend-url.vercel.app`

## Option 3: Local Testing First

Run this to test locally before deploying:
```bash
# Windows
start_local.bat

# Mac/Linux
./start_local.sh
```

## 🎯 Your App Will Be Live At:
- **Frontend**: `https://your-project.vercel.app`
- **Backend**: `https://your-backend.vercel.app`

## ✅ Test Your Deployment:
1. Upload the `test_data.csv` file
2. Try the manufacturing queries
3. Verify all buttons work
4. Check file upload functionality

## 🆘 Need Help?
- Check `DEPLOYMENT.md` for detailed instructions
- Common issues in `TROUBLESHOOTING.md`
- Vercel docs: https://vercel.com/docs 