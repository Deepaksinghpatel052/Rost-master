# Roast Master API

Ek funny AI based API jo har user query ka jawab roast/sarcastic andaaz mein deta hai — Claude (Anthropic) API ke upar bana hua, FastAPI ke saath.

## Setup

1. Virtual environment banao (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```

2. Dependencies install karo:
   ```
   pip install -r requirements.txt
   ```

3. `.env.example` ko copy karke `.env` banao aur apni Anthropic API key daalo:
   ```
   cp .env.example .env
   ```
   Phir `.env` file open karke `ANTHROPIC_API_KEY=` ke aage apni actual key daal do.

   API key yahan se milegi: https://console.anthropic.com/

## Run karna

```
uvicorn main:app --reload
```

Server start ho jayega: `http://127.0.0.1:8000`

Interactive API docs (Swagger UI) yahan milengi: `http://127.0.0.1:8000/docs`

## Endpoint Usage

**POST** `/roast`

Request body:
```json
{
  "message": "Mujhe ek diet plan suggest karo"
}
```

Response:
```json
{
  "reply": "Diet plan? Pehle phone se uth ke kitchen tak chal lo, woh bhi cardio hai. Khao roti-sabzi, chini-tel kam karo, paani zyada piyo — itna kaafi hai."
}
```

## Deployment

Render, Railway, ya kisi bhi platform pe deploy karte waqt:

- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Environment variable mein `ANTHROPIC_API_KEY` set karo platform ke dashboard se (file upload mat karo `.env` ko)

## Project Structure

```
roast-master-api/
├── main.py              # FastAPI app + routes
├── config.py            # Environment variables
├── schemas.py           # Request/response models
├── prompts.py           # Roast Master system prompt
├── services/
│   └── claude_service.py # Claude API call logic
├── requirements.txt
├── .env.example
└── .gitignore
```
