# local_model.py — Local inference handler (zero token cost)
# Member 2 owns this file

import os
import requests

LOCAL_MODEL = os.getenv("LOCAL_MODEL_NAME", "llama3.2:3b")
OLLAMA_URL  = os.getenv("OLLAMA_URL", "http://localhost:11434")

def run_local(task: str) -> str:
    """
    Run the task on the local Ollama model.
    Returns response text. Token cost = 0.
    """
    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/chat",
            json={
                "model": LOCAL_MODEL,
                "messages": [{"role": "user", "content": task}],
                "stream": False
            },
            timeout=60
        )
        response.raise_for_status()
        return response.json()["message"]["content"]

    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Ollama is not running. Start it with: ollama serve"
        )
    except Exception as e:
        raise RuntimeError(f"Local model error: {e}")


if __name__ == "__main__":
    print(run_local("What is the capital of France?"))
