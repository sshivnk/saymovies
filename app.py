from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"  # default Ollama endpoint
MODEL_NAME = "llama3"  # change to any model you have pulled in Ollama


def generate_movie_preview(movie_name: str) -> str:
    """Call a local open-source LLM via Ollama to get
    a preview + brief story for the given movie name.
    """
    system_instructions = (
        "You are a movie assistant. The user will give you the name of a movie "
        "(real or imaginary). You MUST respond in this format:\n\n"
        "Preview: <1–3 sentence trailer-style hook>\n"
        "Brief Story: <1–2 short paragraphs summarizing the story>\n\n"
        "If it is a real movie, keep spoilers light. If it is imaginary, invent a fitting plot.\n"
    )

    prompt = f"""{system_instructions}
Movie name: {movie_name}
Respond now."""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
    }

    try:
        resp = requests.post(OLLAMA_URL, json=payload, timeout=120)
        resp.raise_for_status()
        data = resp.json()
        answer = data.get("response", "").strip()
        if not answer:
            return "Sorry, I couldn't generate a preview."
        return answer
    except Exception as e:
        print("LLM error:", e)
        return "Error contacting the LLM. Please make sure Ollama is running and the model is pulled."


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    movie_name = (data.get("message") or "").strip()

    if not movie_name:
        return jsonify({"reply": "Please type a movie name."}), 400

    reply = generate_movie_preview(movie_name)
    return jsonify({ "reply": reply })


if __name__ == "__main__":
    # Run Flask dev server
    app.run(host="0.0.0.0", port=5000, debug=True)
