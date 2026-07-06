# agent.py — Main agent loop
# Wires router + local model + Fireworks API together

from router import route
from local_model import run_local
from fireworks_client import run_remote

total_tokens_used = 0

def run_agent(task: str) -> tuple:
    """
    Routes task and returns (response, tokens_used).
    Local = 0 tokens. API = actual token count.
    """
    global total_tokens_used
    decision = route(task)

    if decision == "local":
        response = run_local(task)
        print(f"[LOCAL | 0 tokens] {task[:60]}")
        return response, 0
    else:
        response, tokens = run_remote(task)
        total_tokens_used += tokens
        print(f"[API   | {tokens} tokens] {task[:60]}")
        return response, tokens

def get_total_tokens() -> int:
    return total_tokens_used
