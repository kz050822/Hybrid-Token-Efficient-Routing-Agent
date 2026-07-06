# eval.py — Local scoring and benchmarking
# Member 4 owns this file

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "../src"))

from main import run_agent

# -------------------------------------------------------
# Test cases: add expected keyword to check in response
# Set expected=None for manual review
# -------------------------------------------------------
TEST_CASES = [
    {"task": "What is 2 + 2?",             "expected": "4"},
    {"task": "Capital of France?",          "expected": "paris"},
    {"task": "What color is the sky?",      "expected": "blue"},
    {"task": "Who wrote Romeo and Juliet?", "expected": "shakespeare"},
    {"task": "What is Python?",             "expected": "programming"},
    {
        "task"    : "Analyze the causes of World War 1 in detail.",
        "expected": None   # manual review
    },
    {
        "task"    : "Compare Python and JavaScript for backend development",
        "expected": None   # manual review
    },
]

def evaluate():
    print("=" * 60)
    print("  EVAL REPORT")
    print("=" * 60 + "\n")

    total_tokens = 0
    passed       = 0
    failed       = 0
    manual       = 0

    for case in TEST_CASES:
        result   = run_agent(case["task"], verbose=False)
        tokens   = result["tokens"]
        response = result["response"].lower()
        source   = result["source"].upper()
        total_tokens += tokens

        if case["expected"] is None:
            status = "🔍 MANUAL"
            manual += 1
        elif case["expected"].lower() in response:
            status = "✅ PASS"
            passed += 1
        else:
            status = "❌ FAIL"
            failed += 1

        print(f"{status} [{source:5} | {tokens:4} tokens] {case['task'][:60]}")
        if case["expected"] and "FAIL" in status:
            print(f"       Expected '{case['expected']}' in: {result['response'][:80]}")

    print(f"\n{'=' * 60}")
    print(f"  PASS   : {passed}")
    print(f"  FAIL   : {failed}")
    print(f"  MANUAL : {manual}")
    print(f"  TOKENS : {total_tokens}")
    accuracy = passed / (passed + failed) * 100 if (passed + failed) > 0 else 0
    print(f"  ACCURACY: {accuracy:.1f}%")
    print("=" * 60)


if __name__ == "__main__":
    evaluate()
