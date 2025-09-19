# FAQ GenAI Assistant (Gemini REST API)

A simple FAQ assistant using Google Gemini AI that answers user questions based on a provided knowledge base of FAQs using retrieval and LLM-based response generation.

## 🌐 Run in Browser (GitHub)

### Option 1: GitHub Codespaces (Full Features) ⭐
1. Go to your GitHub repository
2. Click the green "Code" button
3. Select "Codespaces" tab
4. Click "Create codespace on main"
5. Wait for environment to load
6. Add your `GEMINI_API_KEY` to `.env` file
7. Run: `uvicorn app:app --host 0.0.0.0 --port 8000`
8. Access via the forwarded port URL

### Option 2: GitHub Pages (Demo Version)
1. Go to repository Settings → Pages
2. Source: "Deploy from a branch"
3. Branch: "main", Folder: "/ (root)"
4. Visit: `https://yourusername.github.io/your-repo-name`
5. Interactive demo with limited functionality

### Option 3: Streamlit Sharing (AI-Powered)
1. Visit https://share.streamlit.io/
2. Connect your GitHub account
3. Deploy from your repository
4. Add `GEMINI_API_KEY` in secrets
5. Access your live Streamlit app

## 🚀 Features

- **Retrieval-Augmented Generation (RAG)**: Combines keyword-based search with AI generation
- **Google Gemini Integration**: Uses Gemini 2.0 Flash model via REST API
- **FastAPI Backend**: RESTful API with automatic documentation
- **Streamlit Web UI**: User-friendly web interface
- **Environment Management**: Secure API key handling with .env files
- **Fallback Mechanism**: Direct FAQ answers if AI fails

## 📋 Requirements

- Python 3.8+
- Google Gemini API key

## 🛠️ Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd FAQ_py
```

### 2. Create virtual environment
```bash
python3 -m venv .faq
source .faq/bin/activate  # On Windows: .faq\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
# Edit .env and add your Gemini API key
```

Get your API key from: https://makersuite.google.com/app/apikey

### 5. Test the setup
```bash
python test_app.py
```

## 🚀 Usage

### FastAPI Server
```bash
# Start the server
uvicorn app:app --reload --host 0.0.0.0 --port 8000

# Test the API
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "What are your working hours?"}'
```

### Streamlit Web UI
```bash
streamlit run streamlit_app.py
```

### API Documentation
Visit http://localhost:8000/docs for interactive API documentation

## 📁 Files Structure

```
FAQ_py/
├── faqs.csv              # FAQ knowledge base
├── retriever.py          # FAQ retrieval logic
├── genai.py             # Gemini API integration
├── app.py               # FastAPI application
├── streamlit_app.py     # Streamlit web interface
├── test_app.py          # Test script
├── test_retriever_only.py # Retriever-only test
├── requirements.txt     # Python dependencies
├── .env.example         # Environment template
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## 🧪 Testing

### Test retriever only
```bash
python test_retriever_only.py
```

### Test full application
```bash
python test_app.py
```

## 🔧 Configuration

### Adding FAQs
Edit `faqs.csv` to add more questions and answers:
```csv
Question,Answer
"Your question here","Your answer here"
```

### Environment Variables
- `GEMINI_API_KEY`: Your Google Gemini API key

## 🌐 Deployment

### Local Development
```bash
uvicorn app:app --reload
```

### Production
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🔗 API Reference

### POST /ask
Ask a question to the FAQ assistant.

**Request Body:**
```json
{
  "question": "Your question here"
}
```

**Response:**
```json
{
  "answer": "Generated or retrieved answer",
  "source": "gemini|direct_faq|fallback",
  "matched_question": "Original FAQ question (if applicable)"
}
```

## 🐛 Troubleshooting

### Common Issues

1. **Import errors**: Make sure virtual environment is activated
2. **API key issues**: Check .env file and API key validity
3. **Proxy issues**: Corporate firewalls may block API calls
4. **CSV parsing errors**: Ensure proper CSV formatting with quotes

### Getting Help

- Check the test scripts for debugging
- Review API documentation at `/docs`
- Open an issue on GitHub

---

Built with ❤️ using Google Gemini AI, FastAPI, and Python
