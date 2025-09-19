import os
import requests
import json
from dotenv import load_dotenv
from retriever import FAQRetriever
from fastapi import FastAPI
from pydantic import BaseModel

# Load environment variables from .env file
load_dotenv()

app = FastAPI()
retriever = FAQRetriever('faqs.csv')

class AskRequest(BaseModel):
    question: str

def call_gemini_api(prompt):
    """Call Gemini API using REST"""
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        return None
    
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
    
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
        
        return None
        
    except Exception as e:
        print(f"Gemini API Error: {e}")
        return None

@app.get('/')
async def root():
    return {
        "message": "FAQ Assistant API", 
        "version": "1.0.0",
        "endpoints": {
            "/ask": "POST with {'question': 'your question'}",
            "/docs": "GET - API documentation",
            "/health": "GET - Health check"
        },
        "status": "healthy"
    }

@app.get('/health')
async def health_check():
    return {"status": "healthy", "service": "FAQ Assistant"}

@app.post('/ask')
async def ask_faq(req: AskRequest):
    # Retrieve relevant FAQ(s)
    faqs = retriever.keyword_search(req.question, top_k=1)
    context = '\n'.join(f"Q: {row['Question']}\nA: {row['Answer']}" for _, row in faqs.iterrows())
    
    prompt = f"""You are a helpful FAQ assistant. Use the provided context to answer the user's question.

Context:
{context}

User Question: {req.question}

Answer:"""
    
    # Try Gemini API
    gemini_response = call_gemini_api(prompt)
    
    if gemini_response:
        return {"answer": gemini_response, "source": "gemini"}
    else:
        # Fallback to direct FAQ answer
        if len(faqs) > 0:
            first_faq = faqs.iloc[0]
            return {
                "answer": first_faq['Answer'], 
                "source": "direct_faq",
                "matched_question": first_faq['Question']
            }
        else:
            return {
                "answer": "I couldn't find a relevant answer in our FAQ. Please contact support.",
                "source": "fallback"
            }
