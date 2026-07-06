# router.py — Task complexity classifier
# Member 1 owns this file

import re

HARD_KEYWORDS = [
    "explain", "analyze", "analyse", "compare", "summarize", "summarise",
    "write a report", "step by step", "reasoning", "evaluate", "discuss",
    "describe in detail", "pros and cons", "difference between", "how does",
    "why does", "what causes", "essay", "research", "critique", "justify"
]

def route(task: str) -> str:
    """
    Returns 'local' or 'api' based on task complexity.
    Local = free (zero tokens)
    API   = paid (Fireworks AI)
    """
    task_lower = task.lower().strip()
    word_count = len(task.split())

    # Long tasks → API
    if word_count > 50:
        return "api"

    # Hard keyword signals → API
    for keyword in HARD_KEYWORDS:
        if keyword in task_lower:
            return "api"

    # Multi-sentence tasks → API
    sentences = re.split(r'[.!?]', task)
    sentences = [s.strip() for s in sentences if s.strip()]
    if len(sentences) > 2:
        return "api"

    # Default → local (free)
    return "local"


if __name__ == "__main__":
    test_tasks = [
        "What is 2 + 2?",
        "Say hello",
        "Analyze the causes of World War 1 in detail.",
        "Write a step by step guide to machine learning",
        "Capital of France?",
        "Compare Python and JavaScript for backend development",
    ]
    for task in test_tasks:
        print(f"[{route(task).upper():5}] {task}")
