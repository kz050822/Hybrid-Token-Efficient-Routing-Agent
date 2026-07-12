# src/fireworks_client.py 

import os
import time
import requests
from dotenv import load_dotenv

# Load .env environment variables
load_dotenv()

FIREWORKS_API_KEY = os.getenv("FIREWORKS_API_KEY")
FIREWORKS_URL     = "https://api.fireworks.ai/inference/v1/chat/completions"

# Maintain configurable design: prioritize environment variables, fallback to the default model
REMOTE_MODEL = os.getenv(
    "FIREWORKS_MODEL",
    "accounts/fireworks/models/llama-v3p1-8b-instruct"
)

def run_remote(task: str, max_retries: int = 3) -> tuple[str, int]:
    """
    Send task to Fireworks AI API with exponential backoff and strict token counting.
    Returns (response_text, total_tokens_used).
    """
    if not FIREWORKS_API_KEY:
        return "Error: FIREWORKS_API_KEY not set in .env file", 0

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

    last_error = "Unknown error"

    for attempt in range(max_retries):
        try:
            # Set timeout to 30 seconds to handle cold starts and network fluctuations
            response = requests.post(FIREWORKS_URL, json=body, headers=headers, timeout=30)
            
            # Key improvement: If an error occurs, print the raw response body (limited to 500 chars) to prevent console spam
            if not response.ok:
                print(
                    f"[API Error Details] Status: {response.status_code}, "
                    f"Body: {response.text[:500]}"
                )
                
            response.raise_for_status()

            data = response.json()

            # Safe parsing to prevent malformed JSON from crashing the program
            choices = data.get("choices")
            if not choices:
                raise ValueError(f"No 'choices' field in response: {data}")

            text = choices[0]["message"]["content"]
            tokens = data.get("usage", {}).get("total_tokens", 0)

            return text, tokens

        except (requests.exceptions.RequestException, ValueError, KeyError) as e:
            last_error = str(e)
            print(f"[Remote API Warning] Attempt {attempt + 1} failed: {e}")
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)

    # Fallback on complete failure to ensure the pipeline continues running
    return f"Remote Execution Failed after {max_retries} attempts: {last_error}", 0


# Local Testing
if __name__ == "__main__":
    print("Testing merged Fireworks API pipeline...")
    
    # Added startup check: verify if environment variables are successfully loaded
    print(f"API Key loaded: {bool(FIREWORKS_API_KEY)}")
    print(f"Using model: {REMOTE_MODEL}")
    
    response_text, tokens_used = run_remote("Explain what an AI router does in 20 words.")
    
    print("\n" + "=" * 40)
    print(f"Response : {response_text}")
    print("=" * 40)
    print(f"Tokens   : {tokens_used}")