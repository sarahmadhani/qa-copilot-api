# QA Copilot API

AI-powered QA testcase generator built with FastAPI and OpenAI-compatible APIs.

## Features

* Generate structured QA test cases using AI
* Context-aware conversation using message history
* JSON-based AI responses
* Configurable AI parameters

  * temperature
  * max_tokens
  * custom guideline
* Token usage metadata
* Response duration tracking
* Scalar API documentation
* Modular project structure

---

# Tech Stack

* Python
* FastAPI
* OpenAI SDK
* AI Sumapod
* Pydantic
* Scalar
* UV

---

# Project Structure

```text
qa-copilot-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── router.py
│   ├── schema.py
│   ├── services.py
│   └── settings.py
│
├── .env
├── .gitignore
└── README.md
```

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/sarahmadhani/qa-copilot-api.git
```

```bash
cd qa-copilot-api
```

---

## 2. Create Virtual Environment

```bash
uv venv
```

---

## 3. Activate Virtual Environment

### macOS / Linux

```bash
source .venv/bin/activate
```

---

## 4. Install Dependencies

```bash
uv pip install fastapi uvicorn openai python-dotenv scalar-fastapi
```

---

# Environment Variables

Create `.env`

```env
OPENROUTER_API_KEY=your-api-key
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
```

---

# Running the Project

```bash
uvicorn app.main:app --reload
```

---

# API Documentation

Open Scalar API Docs:

```text
http://127.0.0.1:8000/scalar
```

---

# API Endpoint

## Generate Testcase

### Request

```http
POST /generate-testcase
```

### Request Body

```json
{
  "message": "Create login test cases using email and password",
  "guideline": "Focus on negative testing",
  "temperature": 0.3,
  "max_tokens": 700
}
```

---

# Sample Response

```json
{
  "success": true,
  "answer": {
    "feature_name": "Login",
    "test_type": "Functional Testing",
    "test_cases": [
      {
        "id": "TC-001",
        "title": "Verify successful login",
        "priority": "High",
        "preconditions": [
          "User account exists"
        ],
        "steps": [
          "Open login page",
          "Input valid email",
          "Input valid password",
          "Click login button"
        ],
        "expected_result": "User redirected to homepage",
        "test_data": {
          "email": "user@example.com"
        }
      }
    ]
  },
  "metadata": {
    "model": "gpt-4o-mini",
    "prompt_tokens": 180,
    "completion_tokens": 250,
    "total_tokens": 430,
    "duration_seconds": 2.14
  }
}
```

---

# AI Features

## Conversation Memory

The API stores conversation history using:

```python
messages.append()
```

This enables context-aware AI responses.

---

## JSON Structured Output

The AI is instructed to return valid JSON for:

* easier parsing
* frontend integration
* database storage
* automation compatibility

---

## Metadata Tracking

The API returns:

* model name
* prompt tokens
* completion tokens
* total tokens
* response duration

---

# Validation

Pydantic validation is used for:

* request validation
* schema enforcement
* auto-generated API docs

Example:

```python
ge=0.0
le=2.0
```

Meaning:

* value must be >= 0.0
* value must be <= 2.0

---

# Future Improvements

* Conversation ID support
* Database integration
* Authentication
* Export to CSV/Excel
* Playwright testcase generation
* AI bug report generator
* Retry mechanism for invalid JSON
* Streaming AI responses

---

# Author

Built by Sarah Ramadhani as part of AI Engineering learning and backend QA automation exploration.
