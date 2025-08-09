# Translator App

A minimal FastAPI web app and CLI to translate text via the LibreTranslate API.

## Setup

1. Ensure Python 3.9+ is installed.
2. Create a virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. (Optional) Configure environment variables in `.env`:

- `LT_API_URL` (default: `https://libretranslate.com`)

## Run the Web App

```bash
uvicorn app.main:app --reload --port 8000
```

Open `http://127.0.0.1:8000` in your browser.

## Use the CLI

```bash
python -m app.cli translate "Hello world" --source en --target es
```

- Use `--source auto` to auto-detect the source language.
- List available languages:

```bash
python -m app.cli languages
```

## Notes
- Uses the public LibreTranslate instance by default which may have rate limits. You can self-host or point to another instance via `LT_API_URL`.