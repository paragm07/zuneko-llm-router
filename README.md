# Intelligent LLM Routing System
AI Engineer Assessment – Zuneko Labs

---

## Overview
This project implements an intelligent LLM routing system that selects the most suitable language model provider based on:

- Prompt complexity
- Cost considerations
- Latency requirements

The system includes:
- Multi-provider support
- Intelligent routing
- Exact and semantic caching
- Retry and failover logic
- Metrics and observability
- Queue-based asynchronous processing

---

## Architecture

User  
↓  
API (FastAPI)  
↓  
Task Queue  
↓  
Worker  
↓  
Intelligent Router  
- Request Analyzer  
- Provider Selector  
- Cache Layer  
- Provider Abstraction  
- Metrics Collector  
↓  
Response  

---

## Key Features

### Multi-provider routing
- Groq (real API)
- Gemini (mock)
- Mock provider

### Intelligent request analysis
Each prompt is analyzed for:
- Estimated tokens
- Complexity (simple or reasoning)

Example:
"analysis": {
"tokens_estimated": 5,
"complexity": "simple"
}


### Cost-aware routing

| Complexity | Provider |
|------------|----------|
| Simple     | Mock     |
| Reasoning  | Groq     |

### Retry and failover
If a provider fails:
- Retry the same provider
- Switch to backup provider

### Caching
- Exact match cache
- Semantic cache

Example:
"cache": {
"hit": true,
"type": "semantic"
}


### Metrics 

Tracks:
- Total requests
- Cache hit rate
- Average latency
- Total cost
- Provider usage

---

## Project Structure

zuneko_llm_router/

├── src/
│ ├── api.py
│ ├── config.py
│ ├── providers/
│ ├── router/
│ ├── cache/
│ ├── metrics/
│ └── queue/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md



---

## Setup Instructions

### 1. Clone the repository

git clone <repo-url>
cd zuneko_llm_router


### 2. Create virtual environment

python -m venv venv


### 3. Install dependencies

pip install -r requirements.txt


### 4. Configure environment variables

Create a `.env` file:

GROQ_API_KEY=your_key
GEMINI_API_KEY=your_key


### 5. Run the API

python -m uvicorn src.api:app --reload

http://127.0.0.1:8000/docs


---

## API Endpoints

### Enqueue request

POST `/enqueue`

{
"prompt": "Explain black holes simply"
}


### Get result

GET `/result/{task_id}`

### Get metrics
GET `/metrics`

---

## Example Trace

{
"analysis": {
"tokens_estimated": 5,
"complexity": "simple"
},
"routing": {
"provider_chain": ["mock", "gemini", "groq"]
},
"execution": {
"provider": "mock",
"latency_ms": 743,
"cost": 0.001
}
}


---

## Limitations
- In-memory queue (not Redis/Kafka)
- Simple heuristic-based complexity analysis
- Only one real provider integrated

---

## Author
Parag Mankeshwar  
AI Engineer Candidate – Zuneko Labs

