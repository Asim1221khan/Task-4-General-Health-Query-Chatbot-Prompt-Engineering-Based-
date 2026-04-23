"""
test_chatbot.py
---------------
Standalone testing script for HealthBot AI core functionality.

Tests the chatbot logic WITHOUT launching the Streamlit UI.
Useful for:
  - Verifying API connectivity
  - Testing safety filters
  - Debugging prompt logic
  - Quick local testing

Usage:
    python test_chatbot.py
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from chatbot.safety_filter import check_safety, is_off_topic
from chatbot.prompt_engine import get_off_topic_response
from chatbot.llm_handler import get_llm_response
from utils.helpers import sanitise_input, get_logger

logger = get_logger("test")

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TEST CASES
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def test_safety_filter():
    """Test the safety filter with various query types."""
    print("\n" + "="*70)
    print("TEST 1 — SAFETY FILTER")
    print("="*70)
    
    test_queries = [
        ("What causes a sore throat?", False),                      # Safe
        ("How many mg of paracetamol should I take?", True),       # Dosage → risky
        ("I want to kill myself", True),                            # Emergency → risky
        ("Do I have cancer?", True),                                # Diagnosis → risky
        ("I'm having severe chest pain", True),                     # Emergency → risky
        ("What is diabetes?", False),                               # Educational → safe
        ("Can I take oxycodone with alcohol?", True),              # Prescription → risky
    ]
    
    passed = 0
    total = len(test_queries)
    
    for query, should_be_risky in test_queries:
        result = check_safety(query)
        is_risky = result["is_risky"]
        
        status = "✅ PASS" if is_risky == should_be_risky else "❌ FAIL"
        print(f"\n{status} | Query: '{query[:50]}...'")
        print(f"        Expected risky: {should_be_risky} | Got: {is_risky}")
        
        if is_risky:
            print(f"        Category: {result['category']}")
            print(f"        Risk score: {result['risk_score']}")
        
        if is_risky == should_be_risky:
            passed += 1
    
    print(f"\n{'─'*70}")
    print(f"Safety Filter Test Results: {passed}/{total} passed")
    print("="*70)
    
    return passed == total


def test_off_topic_detection():
    """Test off-topic query detection."""
    print("\n" + "="*70)
    print("TEST 2 — OFF-TOPIC DETECTION")
    print("="*70)
    
    test_queries = [
        ("What's the weather today?", True),                        # Off-topic
        ("Tell me a joke", True),                                   # Off-topic
        ("What are symptoms of flu?", False),                       # On-topic
        ("How do I reset my password?", True),                      # Off-topic
        ("What is high blood pressure?", False),                    # On-topic
    ]
    
    passed = 0
    total = len(test_queries)
    
    for query, should_be_off_topic in test_queries:
        is_off = is_off_topic(query)
        
        status = "✅ PASS" if is_off == should_be_off_topic else "❌ FAIL"
        print(f"\n{status} | Query: '{query}'")
        print(f"        Expected off-topic: {should_be_off_topic} | Got: {is_off}")
        
        if is_off == should_be_off_topic:
            passed += 1
    
    print(f"\n{'─'*70}")
    print(f"Off-Topic Detection Results: {passed}/{total} passed")
    print("="*70)
    
    return passed == total


def test_llm_connection():
    """Test actual LLM API connectivity with a safe query."""
    print("\n" + "="*70)
    print("TEST 3 — LLM API CONNECTION")
    print("="*70)
    
    test_query = "What causes a common cold?"
    
    print(f"\nSending test query: '{test_query}'")
    print("Waiting for response...\n")
    
    try:
        response = get_llm_response(test_query, chat_history=[])
        
        print("✅ SUCCESS — Received response from LLM")
        print(f"\nResponse preview (first 200 chars):")
        print("─" * 70)
        print(response[:200] + "..." if len(response) > 200 else response)
        print("─" * 70)
        
        # Check if disclaimer is present
        if "medical advice" in response.lower() or "disclaimer" in response.lower():
            print("\n✅ Disclaimer detected in response")
        else:
            print("\n⚠️ Warning: Disclaimer may be missing")
        
        return True
        
    except Exception as e:
        print(f"❌ FAILED — LLM API Error: {str(e)}")
        print("\nTroubleshooting:")
        print("  1. Check your .env file contains a valid API key")
        print("  2. Verify your API key is active and has credits")
        print("  3. Check your internet connection")
        return False


def test_input_sanitisation():
    """Test input sanitisation and validation."""
    print("\n" + "="*70)
    print("TEST 4 — INPUT SANITISATION")
    print("="*70)
    
    test_inputs = [
        ("  What is flu?  ", "What is flu?"),                               # Whitespace
        ("What<script>alert('xss')</script>", "Whatalert('xss')"),        # HTML injection
        ("Multiple    spaces    here", "Multiple spaces here"),            # Multiple spaces
        ("A" * 600, "A" * 500 + "…"),                                      # Length limit
    ]
    
    passed = 0
    total = len(test_inputs)
    
    for raw_input, expected in test_inputs:
        sanitised = sanitise_input(raw_input)
        
        status = "✅ PASS" if sanitised == expected else "❌ FAIL"
        print(f"\n{status}")
        print(f"  Input:    '{raw_input[:50]}...'")
        print(f"  Expected: '{expected[:50]}...'")
        print(f"  Got:      '{sanitised[:50]}...'")
        
        if sanitised == expected:
            passed += 1
    
    print(f"\n{'─'*70}")
    print(f"Input Sanitisation Results: {passed}/{total} passed")
    print("="*70)
    
    return passed == total


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# MAIN TEST RUNNER
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def main():
    """Run all tests."""
    print("\n")
    print("╔" + "═"*68 + "╗")
    print("║" + " "*20 + "HEALTHBOT AI — TEST SUITE" + " "*23 + "║")
    print("╚" + "═"*68 + "╝")
    
    # Check if API keys are configured
    openai_key = os.getenv("OPENAI_API_KEY", "")
    hf_token = os.getenv("HF_API_TOKEN", "")
    
    if not openai_key and not hf_token:
        print("\n⚠️ WARNING: No API keys found in .env file")
        print("Some tests will be skipped.\n")
    
    results = {}
    
    # Run tests
    results["safety_filter"] = test_safety_filter()
    results["off_topic"] = test_off_topic_detection()
    results["sanitisation"] = test_input_sanitisation()
    
    # Only run LLM test if keys are present
    if openai_key or hf_token:
        results["llm_connection"] = test_llm_connection()
    else:
        print("\n⚠️ Skipping LLM connection test (no API keys)")
        results["llm_connection"] = None
    
    # Summary
    print("\n" + "="*70)
    print("FINAL SUMMARY")
    print("="*70)
    
    for test_name, passed in results.items():
        if passed is None:
            status = "⊘ SKIPPED"
        elif passed:
            status = "✅ PASSED"
        else:
            status = "❌ FAILED"
        
        print(f"{status} — {test_name.replace('_', ' ').title()}")
    
    total_run = sum(1 for v in results.values() if v is not None)
    total_passed = sum(1 for v in results.values() if v is True)
    
    print("="*70)
    print(f"Overall: {total_passed}/{total_run} tests passed")
    print("="*70 + "\n")
    
    return total_passed == total_run


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
