# Pathwise - Learn Like the Masters

A learning platform that creates personalized paths using AI.

## Deploy to Railway

1. Push this repo to GitHub
2. Go to [railway.app](https://railway.app)
3. Click "New Project" → "Deploy from GitHub repo"
4. Select this repo
5. Railway auto-detects Python and deploys

Your app will be live at `https://your-app.railway.app`

## Local Development

```bash
pip install -r requirements.txt
python server.py
```

Open http://localhost:8000

## Files

- `server.py` - Flask server (serves app + API proxy)
- `static/index.html` - The Pathwise app
- `requirements.txt` - Python dependencies
- `Procfile` - Tells Railway how to run the app
