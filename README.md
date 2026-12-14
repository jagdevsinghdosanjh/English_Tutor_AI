# Bright English

Bright English is a responsive English learning app for Punjabi-speaking learners. It includes a friendly AI tutor, four skill areas, a beginner-to-advanced starter curriculum, quizzes, vocabulary, and saved learning progress. The frontend uses plain HTML, CSS and JavaScript; the backend is FastAPI with SQLite.

## Run locally on Windows

1. Install Python 3.10 or newer.
2. Open PowerShell in the `backend` folder and create an environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   if (-not (Test-Path .env)) { Copy-Item .env.example .env }
   uvicorn app.main:app --reload
   ```

3. In a second terminal, open the project folder and serve the frontend:

   ```powershell
   cd frontend
   py -m http.server 5500
   ```

4. Visit http://127.0.0.1:5500. The API docs are at http://127.0.0.1:8000/docs.

To enable Gemini responses, add your `GEMINI_API_KEY` to `backend/.env`. Keep that key on the backend; never put it in frontend files. Without a key, the tutor responds with a built-in practice prompt.

## Included

- Responsive dashboard with XP, coins, daily streaks and four learning levels
- Optional account registration and sign in; profile progress, activity, XP, coins and vocabulary are stored in SQLite
- Tutor prompts for beginner-friendly corrections and Punjabi explanations, with optional Gemini responses
- Speaking practice using browser speech recognition and text-to-speech on supported browsers
- Listening, speaking, reading, grammar, vocabulary and writing lessons across four levels
- Quick quiz with immediate correct-answer feedback
- Guest mode that keeps practice and vocabulary on the current browser
- FastAPI endpoints for accounts, tutor chat, lessons, quizzes, progress and vocabulary

The app starts in guest mode. Select the profile menu in the lower left to create an account or sign in. Gemini is optional: add your key to `backend/.env`; it stays on the backend. Without a key, tutor chat uses an offline practice response. Voice input requires a supported browser and microphone permission.
