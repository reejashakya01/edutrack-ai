"""
EduTrack AI - Backend
- Serves the frontend
- Proxies AI study-insight requests to DeepSeek (key stays server-side)
"""

import os
import requests
from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv

load_dotenv()
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

if not DEEPSEEK_API_KEY:
    raise RuntimeError("DEEPSEEK_API_KEY missing in .env (copy .env.example to .env)")

DEEPSEEK_URL = "https://api.deepseek.com/chat/completions"
app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/insight", methods=["POST"])
def insight():
    """Proxy to DeepSeek - the key NEVER leaves this server."""
    data = request.get_json() or {}
    subjects = data.get("subjects", [])
    total_hours = data.get("total_hours", 0)

    if not subjects:
        return jsonify({"error": "No subjects provided"}), 400

    lines = "\n".join(
        f"- {s['name']}: {s['hours']}h studied, score {s['score']}%, target {s['target']}%"
        for s in subjects
    )
    prompt = (
        "You are a supportive academic coach.\n"
        f"Total hours: {total_hours}\nSubjects:\n{lines}\n\n"
        "Write a 4-6 sentence personalized study insight: strongest/weakest subject, "
        "where to focus next, a realistic weekly hour recommendation, and one motivating line. "
        "Do not invent data."
    )

    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "You are a helpful academic study coach."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.5,
        "max_tokens": 320,
    }

    try:
        r = requests.post(DEEPSEEK_URL, headers=headers, json=payload, timeout=30)
        r.raise_for_status()
        text = r.json()["choices"][0]["message"]["content"].strip()
        return jsonify({"insight": text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
