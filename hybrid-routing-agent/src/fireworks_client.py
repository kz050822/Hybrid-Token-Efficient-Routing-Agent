# fireworks_client.py — Fireworks AI API handler
# Member 3 owns this file

import os
import requests
from dotenv import load_dotenv

load_dotenv()

FIREWORKS_API_KEY = os.getenv("FIREWORKS_API_KEY")
FIREWORKS_URL     = "https://api.fireworks.ai/inference/v1/chat/completions"

# Update this model name once revealed on launch day
REMOTE_MODEL = os.getenv(
    "FIREWORKS_MODEL",
    "accounts/fireworks/models/llama-v3p1-8b-instruct"
)

def run_remote(task: str) -> tuple[str, int]:
    """
    Send task to Fireworks AI API.
    Returns (response_text, total_tokens_used).
    """
    if not FIREWORKS_API_KEY:
        raise ValueError("FIREWORKS_API_KEY not set in .env file")

    headers = {
        "Authorization": f"Bearer {FIREWORKS_API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": REMOTE_MODEL,
        "messages": [{"role": "user", "content": task}],
        "max_tokens": 512,
        "temperature": 0.2
    }

    response = requests.post(
        FIREWORKS_URL,
        json=body,
        headers=headers,
        timeout=30
    )
    response.raise_for_status()

    data      = response.json()
    text      = data["choices"][0]["message"]["content"]
    tokens    = data["usage"]["total_tokens"]

    return text, tokens


if __name__ == "__main__":
    response, tokens = run_remote("Explain what an AI router does.")
    print(f"Response : {response}")
    print(f"Tokens   : {tokens}")
