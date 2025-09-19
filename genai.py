import requests
import json
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def generate_answer(context, question):
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        return "ERROR: GEMINI_API_KEY not set in .env file"
    
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
    
    prompt = f"""You are a helpful FAQ assistant. Use the provided context to answer the user's question.

Context:
{context}

User Question: {question}

Answer:"""
    
    headers = {
        'Content-Type': 'application/json',
        'X-goog-api-key': api_key
    }
    
    data = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        
        result = response.json()
        
        # Extract the text from the response
        if 'candidates' in result and len(result['candidates']) > 0:
            content = result['candidates'][0]['content']
            if 'parts' in content and len(content['parts']) > 0:
                return content['parts'][0]['text']
        
        return "Sorry, I couldn't generate a response."
        
    except requests.exceptions.RequestException as e:
        print(f"Request Error: {e}")
        # Fallback response if API fails
        return f"Sorry, I couldn't generate a response. Based on the context: {context.split('A: ')[-1] if 'A: ' in context else 'Please check our FAQ.'}"
    except Exception as e:
        print(f"General Error: {e}")
        return "Sorry, there was an error processing your request."
