# 🚀 Quick Deployment Guide

## Prerequisites
- Google Gemini API key ([Get it here](https://makersuite.google.com/app/apikey))
- GitHub account (for easy deployment)

## Option 1: Railway (Recommended - Easiest)

1. **Go to [railway.app](https://railway.app) and sign up**
2. **Click "New Project" → "Deploy from GitHub repo"**
3. **Connect your GitHub account and select this repository**
4. **Add environment variable:**
   - Name: `GEMINI_API_KEY`
   - Value: Your actual Gemini API key
5. **Deploy** - Railway will automatically detect it's a Flask app
6. **Get your URL** (e.g., `https://your-app.railway.app`)

## Option 2: Render

1. **Go to [render.com](https://render.com) and sign up**
2. **Click "New +" → "Web Service"**
3. **Connect your GitHub repository**
4. **Configure:**
   - Name: `your-chatbot-name`
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. **Add environment variable:**
   - Key: `GEMINI_API_KEY`
   - Value: Your actual Gemini API key
6. **Deploy**

## Option 3: Heroku

1. **Install Heroku CLI and login:**
   ```bash
   heroku login
   ```
2. **Create app:**
   ```bash
   heroku create your-app-name
   ```
3. **Set environment variable:**
   ```bash
   heroku config:set GEMINI_API_KEY=your_actual_key
   ```
4. **Deploy:**
   ```bash
   git add .
   git commit -m "Initial deployment"
   git push heroku main
   ```

## After Deployment

1. **Test your API:**
   - Visit `https://your-app-url.railway.app/` to see API info
   - Visit `https://your-app-url.railway.app/health` for health check

2. **Update your Next.js project:**
   ```javascript
   // Replace localhost:5000 with your deployed URL
   const API_URL = 'https://your-app-url.railway.app';
   
   const response = await fetch(`${API_URL}/chat`, {
     method: 'POST',
     headers: { 'Content-Type': 'application/json' },
     body: JSON.stringify({ message: userMessage })
   });
   ```

## Troubleshooting

- **API Key Error**: Double-check your Gemini API key
- **Build Failures**: Ensure all files are committed to GitHub
- **CORS Issues**: The app includes CORS headers, but check platform settings
- **Port Issues**: Most platforms auto-detect Flask apps

## Need Help?

- Check the main README.md for detailed instructions
- Review the code comments for explanations
- Test locally first with `python app.py`
- Use the test script: `python test_api.py`
