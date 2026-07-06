# main.py — Entry point
# Run this file to start the agent

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from agent import run_agent, get_total_tokens

if __name__ == "__main__":
    # Sample tasks for testing — real tasks revealed on launch day
    tasks = [
        "What is 2 + 2?",
        "Say hello in French",
        "Analyze the causes and long-term effects of World War 1 in detail",
        "What is the capital of Japan?",
        "Compare supervised vs unsupervised machine learning with examples",
        "Define AI",
    ]

    print("=" * 60)
    print("🤖 Hybrid Token-Efficient Routing Agent")
    print("=" * 60)

    results = []
    for task in tasks:
        response, tokens = run_agent(task)
        results.append({"task": task, "response": response, "tokens": tokens})

    print("=" * 60)
    print(f"✅ Tasks completed: {len(tasks)}")
    print(f"💰 Total API tokens used: {get_total_tokens()}")
    print("=" * 60)
