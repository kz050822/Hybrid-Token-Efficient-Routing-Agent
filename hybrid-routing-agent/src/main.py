# main.py — Main agent loop
# Member 5 owns this file

import sys
import json
from router import route
from local_model import run_local
from fireworks_client import run_remote

def run_agent(task: str, verbose: bool = True) -> dict:
    """
    Main entry point. Routes task and returns result dict.
    """
    decision = route(task)

    if decision == "local":
        response = run_local(task)
        tokens   = 0
        source   = "local"
    else:
        response, tokens = run_remote(task)
        source = "api"

    result = {
        "task"    : task,
        "source"  : source,
        "response": response,
        "tokens"  : tokens
    }

    if verbose:
        icon = "🏠" if source == "local" else "☁️"
        print(f"{icon} [{source.upper():5} | tokens: {tokens}]")
        print(f"   Task    : {task[:80]}")
        print(f"   Response: {response[:120]}")
        print()

    return result


def run_batch(tasks: list[str]) -> dict:
    """
    Run a list of tasks and return summary stats.
    """
    results      = []
    total_tokens = 0
    local_count  = 0
    api_count    = 0

    print("=" * 60)
    print("  HYBRID TOKEN-EFFICIENT ROUTING AGENT")
    print("=" * 60 + "\n")

    for task in tasks:
        result = run_agent(task)
        results.append(result)
        total_tokens += result["tokens"]
        if result["source"] == "local":
            local_count += 1
        else:
            api_count += 1

    print("=" * 60)
    print(f"  SUMMARY")
    print(f"  Total tasks   : {len(tasks)}")
    print(f"  Local (free)  : {local_count}")
    print(f"  API (paid)    : {api_count}")
    print(f"  Total tokens  : {total_tokens}")
    print("=" * 60)

    return {
        "results"     : results,
        "total_tokens": total_tokens,
        "local_count" : local_count,
        "api_count"   : api_count
    }


if __name__ == "__main__":
    sample_tasks = [
        "What is 2 + 2?",
        "Capital of France?",
        "Say hello in Spanish",
        "Analyze the causes of World War 1 in detail.",
        "Compare Python and JavaScript for backend development",
        "Write a step by step guide to machine learning",
    ]
    run_batch(sample_tasks)
