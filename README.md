# AI SaaS Lead Intelligence System

## Overview

This project implements an **AI-powered lead handling and content generation system** designed for SaaS platforms like **KeaBuilder**.

It enhances:

* Lead qualification
* Automated AI responses
* User experience through intelligent workflows

The system follows a **backend-first architecture** using FastAPI, with a lightweight Streamlit UI for demonstration.

---

## Features

## Lead Handling

* Classifies leads into:

  * Hot
  * Warm
  * Cold
* Based on:

  * Message intent
  * Email type
  * Configurable scoring rules

---

###  AI Response Generation

* Uses local LLM (Ollama)
* Generates contextual replies based on:

  * Lead score
  * User message
  * Previous interactions

---

###  Memory System

* Stores recent user inputs
* Provides context-aware responses

---

###  Config-Driven (Hyperparameters)

All important parameters are configurable:

* Keyword weights
* Scoring thresholds
* LLM temperature & tokens
* Memory size

---

###  Streamlit UI

* Simple frontend for demonstration
* Simulates SaaS user interaction
* Calls backend APIs in real-time

---

##  Architecture

```
User (Streamlit UI)
        ↓
FastAPI Backend (Routes)
        ↓
Services Layer
  - Scoring
  - AI Generation
  - Memory
        ↓
Database (SQLite)
        ↓
Response → UI
```

---

##  Project Structure

```
naukri_ai_saas_system/
│
├── app/
│   ├── __init__.py
│   ├── main.py                # FastAPI entry point
│   ├── config.py              # Hyperparameters
│   ├── database.py            # DB setup
│   ├── models.py              # SQLAlchemy models
│   ├── schemas.py             # Pydantic schemas
│
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── lead.py            # Lead processing API
│   │   ├── content.py         # Content generation API
│
│   ├── services/
│   │   ├── __init__.py
│   │   ├── scoring.py         # Lead scoring logic
│   │   ├── ai_service.py      # LLM integration (Ollama)
│   │   ├── memory_service.py  # Context memory
│
├── streamlit_app.py           # UI (frontend)
├── requirements.txt
├── README.md
```

---

##  Setup Instructions

### 1️ Clone the Repository

```
git clone <your-repo-link>
cd naukri_ai_saas_system
```

---

### 2️ Install Dependencies

```
pip install -r requirements.txt
```

---

### 3️ Install Ollama (for AI)

Download from:
👉 https://ollama.com

Pull lightweight model:

```
ollama pull phi
```

---

### 4️ Run Backend (FastAPI)

```
uvicorn app.main:app --reload
```

Open:
 http://127.0.0.1:8000/docs

---

### 5️ Run UI (Streamlit)

```
streamlit run streamlit_app.py
```

Open:
 http://localhost:8501

---

##  API Endpoints

The backend exposes REST APIs used by the UI or can be tested directly via Swagger.

---

###  POST `/lead/process`

Processes a lead, scores it, and generates an AI response.

#### Input (JSON)

```json
{
  "name": "John",
  "email": "john@company.com",
  "message": "I want demo and pricing urgently"
}
```

#### Output (JSON)

```json
{
  "score": "Hot",
  "reply": "AI-generated response..."
}
```

 Note:

* This endpoint is internally used by the Streamlit UI
* Can also be tested via Swagger UI

---

###  POST `/content/generate`

Generates funnel or marketing content based on product input.

---

##  Performance Optimization

* Lightweight model (`phi`) for faster inference
* Reduced token generation
* Minimal prompt design
* Optional async support for LLM calls

---

##  Design Decisions

* Hybrid system:

  * Rule-based scoring
  * LLM-based generation

* Config-driven architecture:

  * Easy tuning without code changes

---

##  Future Improvements

* Multi-user memory support
* Semantic search using embeddings
* Async database integration
* Deployment with Docker
* Advanced UI dashboard

---


##  Conclusion

This project demonstrates:

* Real-world AI system design
* Backend architecture for SaaS platforms
* Practical use of LLMs without overengineering

---

##  Author

Bharath V R
bharathvr2025@gmail.com