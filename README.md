# Movie Preview Chatbot (Flask + Ollama)

This is a simple Flask web app with a chat-style UI.  
You type a **movie name** (real or imaginary), and a local **Ollama** LLM
(e.g. `llama3`) returns:

- a short **Preview** (trailer-style hook)
- a **Brief Story** (short plot / summary)

## Prerequisites

1. **Python 3.9+** installed
2. **Ollama** installed from the official site
3. At least one model pulled, for example:

```bash
ollama pull llama3
```

You can use any other model name as long as you update `MODEL_NAME` in `app.py`.

## How to run

1. Start your Ollama model in the background (optional, Ollama can also lazy-load):

```bash
ollama serve  # usually runs automatically
# Optionally test:
ollama run llama3
```

2. Install Python dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Flask app:

```bash
python app.py
```

4. Open your browser and go to:

```
http://127.0.0.1:5000
```

5. Type a movie name like **Inception** or make up one like **The Last Star Voyager**.  
The bot will respond with:

- `Preview: ...`
- `Brief Story: ...`

## Changing the model

Edit `app.py` and change:

```python
MODEL_NAME = "llama3"
```

to any model you have in Ollama, for example:

```python
MODEL_NAME = "llama2"
# or
MODEL_NAME = "mistral"
```

## Notes

- All LLM calls happen **locally** via Ollama (`http://localhost:11434`).
- No API keys or external services are required.
