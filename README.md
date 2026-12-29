# EduTrack AI

A study tracker web app with charts and AI-powered coaching via the DeepSeek API.

## Features
- Add subjects with hours studied, current score, and target score
- Live bar charts (study hours + score vs target) using Chart.js
- AI study coach powered by DeepSeek (server-side proxy, key never exposed)
- Data persists in browser localStorage (no database needed)

## Tech Stack
- **Backend:** Flask (Python)
- **Frontend:** HTML / CSS / vanilla JS + Chart.js
- **AI:** DeepSeek Chat API
- **Security:** .env + server-side proxy endpoint

## Quick Start

    git clone <your-repo-url>
    cd edutrack-ai
    python -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env
    # edit .env with your real key
    python app.py

Open http://localhost:5000

## Environment Variables

| Variable | Description |
|---|---|
| DEEPSEEK_API_KEY | Your DeepSeek API key (get one at platform.deepseek.com) |

## Deploy (Render.com)

1. Push repo to GitHub
2. Render -> New Web Service -> connect repo
3. Add environment variable DEEPSEEK_API_KEY
4. Start command: gunicorn app:app

## Security
The API key is stored in .env (gitignored) and only read by the Flask backend.
The browser never sees the key - it only calls /api/insight on your server.
