# Roast Master API

A funny AI-based API that replies to every user query in a roast/sarcastic style. It supports two LLM providers — a local model via **Ollama** (default, free, runs on your machine) and a cloud model via the **Anthropic Claude API** (optional, can be toggled on/off through an endpoint).

Built with **FastAPI**.

## Features

- Replies to any query in a sarcastic, roast-style tone, while still giving a useful answer
- Matches the language/script of the user's message (English, Hindi, Hinglish, etc.)
- Two LLM backends:
  - **Local (default):** Ollama running on your own machine — free, no internet required after setup
  - **Cloud (optional):** Anthropic Claude API — higher quality responses, requires an API key
- A toggle endpoint to switch between local and cloud at runtime
- A status endpoint to check which provider is currently active

## Project Structure

```
roast-master-api/
├── main.py                     # FastAPI app + routes
├── config.py                   # Environment variables (Claude API key, model settings)
├── schemas.py                  # Request/response models (Pydantic)
├── prompts.py                  # Roast Master system prompt
├── llm_config.py                # Stores and manages the cloud/local toggle state
├── services/
│   ├── claude_service.py        # Calls the Claude (cloud) API
│   ├── ollama_service.py         # Calls the Ollama (local) API
│   └── llm_router.py             # Decides which provider to call based on the toggle
├── requirements.txt
├── .env.example
└── .gitignore
```

## Prerequisites

- Python 3.11 or 3.12 recommended (avoid very new versions like 3.14, some packages may not have pre-built wheels yet)
- [Ollama](https://ollama.com/download) installed and running, for the local LLM
- An Anthropic API key (only needed if you plan to use the cloud option) — get one at https://console.anthropic.com/

## Setup

### 1. Set up the local LLM (Ollama)

This project uses Ollama as the default LLM provider, so no API costs are needed to run it.

1. Download and install Ollama from: https://ollama.com/download
2. Verify the installation:
   ```
   ollama --version
   ```
3. Pull the model used by this project:
   ```
   ollama pull phi3:mini
   ```
   This downloads a small (~2.3GB) model that works reasonably well on machines with 8GB RAM and no GPU.
4. Confirm Ollama is running and responding:
   ```
   ollama run phi3:mini
   ```
   Type something like "hello" and check you get a reply. Exit with `/bye`.

Ollama runs its own local API server at `http://localhost:11434` in the background — this project talks to that server directly, you don't need to start anything extra.

### 2. Set up the project

1. Create a virtual environment (recommended):
   ```
   python -m venv venv
   ```
   Activate it:
   ```
   # Windows (PowerShell)
   venv\Scripts\activate

   # Windows (CMD)
   venv\Scripts\activate.bat

   # macOS/Linux
   source venv/bin/activate
   ```

   > **Windows PowerShell note:** if you get a "running scripts is disabled" error, run this once:
   > ```
   > Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   > ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. (Optional — only needed for the cloud option) Copy `.env.example` to `.env`:
   ```
   cp .env.example .env
   ```
   Then open `.env` and add your Anthropic API key:
   ```
   ANTHROPIC_API_KEY=your_actual_key_here
   ```
   If you only plan to use the local (Ollama) provider, you can skip this step entirely — the app works fine without an API key as long as cloud mode stays off.

## Running the project

Make sure Ollama is running in the background, then start the API:

```
uvicorn main:app --reload
```

The server will start at: `http://127.0.0.1:8000`

Interactive API docs (Swagger UI) are available at: `http://127.0.0.1:8000/docs`

## Endpoints

### `POST /roast`

Sends a message and gets back a roast-style reply, using whichever provider is currently active (local by default).

Request body:
```json
{
  "message": "Suggest me a diet plan"
}
```

Response:
```json
{
  "reply": "A diet plan? Step one: get off the couch. Step two: eat real food, not whatever you're scrolling past on your phone right now.",
  "provider": "local"
}
```

### `GET /llm-status`

Checks which provider is currently active.

Response:
```json
{
  "cloud_enabled": false,
  "active_provider": "local"
}
```

### `POST /llm-toggle`

Switches between cloud (Claude) and local (Ollama).

Request body to enable cloud:
```json
{
  "enabled": true
}
```

Request body to switch back to local:
```json
{
  "enabled": false
}
```

Response:
```json
{
  "cloud_enabled": true,
  "active_provider": "cloud"
}
```

> Note: if you enable cloud mode without setting `ANTHROPIC_API_KEY` in `.env`, the `/roast` endpoint will return a clear error explaining the key is missing.

### `GET /health`

Simple health check, useful for hosting platforms.

## Switching Models

- **Ollama model**: change `OLLAMA_MODEL` in `services/ollama_service.py` if you want to use a different local model (after pulling it with `ollama pull <model-name>`).
- **Claude model**: change `CLAUDE_MODEL` in `config.py`.

## Deployment Notes

If deploying the cloud-only setup (e.g. on Render, Railway, etc.):

- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Set `ANTHROPIC_API_KEY` as an environment variable in the platform's dashboard (don't upload your `.env` file)
- Ollama (local mode) only works on a machine where Ollama is actually installed and running — it won't work on most standard cloud hosting unless Ollama is also deployed there. For typical cloud deployments, you'd keep cloud mode (`/llm-toggle` with `enabled: true`) as the active provider.