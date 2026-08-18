# LLM Chatbot

A Python CLI chatbot that lets you have an ongoing conversation with Google's Gemini AI model directly from the terminal.

## What it does

- Takes user input and sends it to the Gemini API
- Prints the AI's response
- Runs in a loop so you can have multiple exchanges in one session
- Exits cleanly when the user types "quit" (case-insensitive)
- Handles empty input and API errors gracefully without crashing

## Tech used

- Python
- `google-genai` SDK
- `python-dotenv` for secure API key storage
- Google Gemini API (gemini-3.5-flash-lite)

## How to run

```bash
pip install google-genai python-dotenv
```
Create a `.env` file with:
GEMINI_API_KEY="your-key-here"

Then run:
```bash
python chatbot.py
```

## What I learned building this

- How to securely store and load an API key using `.env` and `python-dotenv`, keeping it out of version control with `.gitignore`
- The difference between client-side errors (wrong model name, bad request) and server-side/account-side errors (503 server overload, 429 rate limits) — and that they require different responses
- How to read a provider's actual rate-limit dashboard to diagnose a quota issue precisely, rather than guessing
- That different models from the same provider can have very different usage limits, and picking the right one for active development matters
- Not to trust a specific API method or model name from memory (mine or an AI's) without checking current official documentation