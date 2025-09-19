#!/usr/bin/env python3
"""
Simple test script without Gemini API to test retriever only
"""
import os
import sys
from retriever import FAQRetriever

def test_retriever_only():
    """Test the FAQ retriever functionality"""
    print("=== Testing FAQ Retriever Only ===")
    
    try:
        retriever = FAQRetriever('faqs.csv')
        
        # Test multiple queries
        test_queries = [
            "password reset",
            "working hours", 
            "refund",
            "customer support"
        ]
        
        for query in test_queries:
            print(f"\nQuery: '{query}'")
            faqs = retriever.keyword_search(query, top_k=1)
            
            if len(faqs) > 0:
                for _, row in faqs.iterrows():
                    print(f"  Q: {row['Question']}")
                    print(f"  A: {row['Answer']}")
            else:
                print("  No matching FAQs found")
                
        print("\n✅ Retriever test completed successfully!")
        
    except Exception as e:
        print(f"❌ Retriever test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_retriever_only()
