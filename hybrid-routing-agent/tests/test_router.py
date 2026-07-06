# test_router.py — Unit tests for router
import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../src"))

from router import route

def test_simple_tasks_go_local():
    assert route("What is 2 + 2?")       == "local"
    assert route("Capital of France?")   == "local"
    assert route("Say hello")            == "local"

def test_complex_tasks_go_api():
    assert route("Analyze the causes of World War 1 in detail.") == "api"
    assert route("Compare Python and JavaScript")                == "api"
    assert route("Write a step by step guide to machine learning") == "api"

if __name__ == "__main__":
    test_simple_tasks_go_local()
    test_complex_tasks_go_api()
    print("✅ All tests passed!")
