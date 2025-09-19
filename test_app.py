#!/usr/bin/env python3
"""
Simple test script to verify the FAQ assistant works with Gemini API
"""
import os
import sys
from dotenv import load_dotenv
from retriever import FAQRetriever
from genai import generate_answer

# Load environment variables from .env file
load_dotenv()

def test_retriever():
    """Test the FAQ retriever functionality"""
    print("Testing FAQ Retriever...")
    retriever = FAQRetriever('faqs.csv')
    
    # Test query
    query = "password reset"
    faqs = retriever.keyword_search(query, top_k=1)
    
    print(f"Query: {query}")
    print(f"Retrieved FAQs: {len(faqs)}")
    for _, row in faqs.iterrows():
        print(f"Q: {row['Question']}")
        print(f"A: {row['Answer']}")
    
    return faqs

def test_gemini():
    """Test Gemini API integration"""
    print("\nTesting Gemini API...")
    
    # Check if API key is set
    if not os.getenv('GEMINI_API_KEY'):
        print("ERROR: GEMINI_API_KEY environment variable not set!")
        print("Please set it with: export GEMINI_API_KEY=your-api-key")
        return False
    
    # Test context and question
    context = "Q: How can I reset my password?\nA: You can reset your password using the 'Forgot Password' option on the login page."
    question = "How do I reset my password?"
    
    try:
        answer = generate_answer(context, question)
        print(f"Question: {question}")
        print(f"Generated Answer: {answer}")
        return True
    except Exception as e:
        print(f"ERROR: {e}")
        return False

def main():
    """Run all tests"""
    print("=== FAQ Assistant Test ===")
    
    # Test retriever
    try:
        faqs = test_retriever()
    except Exception as e:
        print(f"Retriever test failed: {e}")
        return
    
    # Test Gemini
    success = test_gemini()
    
    if success:
        print("\n✅ All tests passed! Your FAQ assistant is ready.")
    else:
        print("\n❌ Tests failed. Check your setup.")

if __name__ == "__main__":
    main()
