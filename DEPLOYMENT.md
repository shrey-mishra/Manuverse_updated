# 🚀 Deployment Guide for ManuVerse.AI

## Frontend Deployment (React on Vercel)

### 1. Prepare for Deployment

The `vercel.json` file is already configured for your React frontend deployment.

### 2. Environment Variables

Before deploying, you need to set up environment variables:

#### For Local Development:
Create a file `frontend/.env.local` with:
```
REACT_APP_API_URL=http://localhost:5000
```

#### For Production (Vercel):
Set the environment variable in Vercel dashboard:
- `REACT_APP_API_URL` = `https://your-backend-url.vercel.app`

### 3. Deploy Frontend

1. **Install Vercel CLI:**
   ```bash
   npm i -g vercel
   ```

2. **Login to Vercel:**
   ```bash
   vercel login
   ```

3. **Deploy from project root:**
   ```bash
   vercel
   ```

4. **Follow the prompts:**
   - Set up and deploy: `Y`
   - Which scope: Select your account
   - Link to existing project: `N`
   - Project name: `manuverse-ai-frontend`
   - Directory: `./` (root directory)
   - Override settings: `N`

## Backend Deployment (Python Flask on Vercel)

### 1. Create Backend Vercel Configuration

Create `api_bridge/vercel.json`:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app.py"
    }
  ]
}
```

### 2. Create requirements.txt (if not exists)
Make sure `api_bridge/requirements.txt` includes:
```
flask
pandas
numpy
matplotlib
seaborn
plotly
openpyxl
xlrd
flask-cors
```

### 3. Deploy Backend

1. **Navigate to backend directory:**
   ```bash
   cd api_bridge
   ```

2. **Deploy backend:**
   ```bash
   vercel
   ```

3. **Follow the prompts:**
   - Set up and deploy: `Y`
   - Which scope: Select your account
   - Link to existing project: `N`
   - Project name: `manuverse-ai-backend`
   - Directory: `./` (api_bridge directory)
   - Override settings: `N`

### 4. Update Frontend API URL

After backend deployment, get the backend URL and update the frontend environment variable:

1. **Get backend URL from Vercel dashboard**
2. **Update frontend environment variable:**
   - Go to Vercel dashboard → Frontend project → Settings → Environment Variables
   - Set `REACT_APP_API_URL` to your backend URL
3. **Redeploy frontend:**
   ```bash
   vercel --prod
   ```

## Alternative: Deploy Both Together

### 1. Create Root vercel.json for Monorepo
Replace the current `vercel.json` with:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "frontend/package.json",
      "use": "@vercel/static-build",
      "config": {
        "distDir": "build"
      }
    },
    {
      "src": "api_bridge/app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/api/(.*)",
      "dest": "api_bridge/app.py"
    },
    {
      "src": "/static/(.*)",
      "dest": "/frontend/static/$1"
    },
    {
      "src": "/(.*)",
      "dest": "/frontend/index.html"
    }
  ]
}
```

### 2. Deploy Everything
```bash
vercel
```

## Post-Deployment

1. **Test the application** at your Vercel URL
2. **Upload test files** using the paperclip button
3. **Try manufacturing queries** from the insight cards
4. **Verify all functionality** works as expected

## Troubleshooting

### Common Issues:

1. **CORS Errors:**
   - Ensure backend has CORS enabled
   - Check API URL is correct

2. **Build Failures:**
   - Check all dependencies are in package.json
   - Verify Node.js version compatibility

3. **API Connection Issues:**
   - Verify environment variables are set
   - Check backend is deployed and accessible

### Support:
- Vercel Documentation: https://vercel.com/docs
- React Deployment: https://create-react-app.dev/docs/deployment/
- Flask Deployment: https://flask.palletsprojects.com/en/2.0.x/deploying/ 