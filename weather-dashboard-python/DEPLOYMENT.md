# Deployment Guide - Weather Dashboard

## 🚀 Deploy to Streamlit Community Cloud (FREE & RECOMMENDED)

### Prerequisites
- GitHub account
- Your project pushed to a public GitHub repository

### Step-by-Step Deployment

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Weather Dashboard"
   git branch -M main
   git remote add origin https://github.com/yourusername/weather-dashboard-python.git
   git push -u origin main
   ```

2. **Deploy to Streamlit Cloud:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Connect your GitHub account
   - Select your repository: `weather-dashboard-python`
   - Main file path: `app.py`
   - Click "Deploy!"

3. **Add API Key (IMPORTANT):**
   - In your app dashboard, click "⚙️ Settings"
   - Go to "Secrets"
   - Add this content:
   ```toml
   OPENWEATHER_API_KEY = "your_actual_api_key_here"
   ```
   - Click "Save"

4. **Your app will be live at:**
   `https://your-app-name.streamlit.app`

---

## 🎯 Alternative Deployment Options

### Railway.app
1. Connect GitHub repository
2. Auto-deploys Python apps
3. Add environment variable: `OPENWEATHER_API_KEY`

### Render.com
1. Connect GitHub repository  
2. Select "Web Service"
3. Add environment variable: `OPENWEATHER_API_KEY`

### Heroku
1. Create `Procfile`:
   ```
   web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
   ```
2. Deploy via Heroku CLI
3. Add config var: `OPENWEATHER_API_KEY`

---

## 📋 Pre-deployment Checklist

- ✅ `.env` file is in `.gitignore` (keeps API key private)
- ✅ `requirements.txt` contains all dependencies
- ✅ `app.py` is the main entry point
- ✅ Code handles missing API keys gracefully
- ✅ All files are committed to repository

---

## 🔧 Troubleshooting

**App won't start?**
- Check if all dependencies are in `requirements.txt`
- Verify Python version compatibility

**API errors?**
- Ensure API key is correctly added to secrets/environment variables
- Check API key is valid on OpenWeatherMap dashboard

**Deployment failed?**
- Check repository is public (for Streamlit Cloud free tier)
- Verify main file is named `app.py`

---

## 🌟 Your Live App Features

Once deployed, users can:
- View real-time weather for 5 US cities
- Interact with temperature and humidity charts
- Explore detailed city weather information
- Access from any device with internet connection

**Share your live URL with employers, friends, and on social media!** 🎉