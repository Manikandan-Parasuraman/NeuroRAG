# NeuroRAG

![Build Status](https://img.shields.io/badge/build-passing-brightgreen)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python Version](https://img.shields.io/badge/python-3.9%2B-blue)

## Project Overview
NeuroRAG is a Retrieval-Augmented Generation (RAG) system designed to combine the power of large language models (LLMs) with efficient retrieval mechanisms. It leverages ChromaDB for vector similarity searches, integrates the Ollama free model for natural language processing, and is fully containerized using Docker for scalable deployments.

---

## Project Structure

```
NeuroRAG/
├── app/
│   ├── main.py                # FastAPI entry point
│   ├── api/
│   │   └── routes.py          # API route definitions
│   ├── core/
│   │   ├── config.py          # Configuration settings
│   │   ├── logging.py         # Logging setup
│   │   └── security.py        # Security utilities
│   ├── rag/
│   │   ├── generator.py       # LLM integration (Ollama)
│   │   ├── hybrid_search.py   # BM25 and hybrid search logic
│   │   ├── ingestion.py       # Data ingestion pipeline
│   │   ├── memory.py          # Session memory management
│   │   ├── pipeline.py        # RAG pipeline orchestration
│   │   ├── reranker.py        # Document reranking logic
│   │   └── retriever.py       # ChromaDB integration
├── chroma_db/                 # Persistent storage for ChromaDB
├── data/                      # Data files for ingestion
├── logs/                      # Log files
├── Dockerfile                 # Dockerfile for containerizing the app
├── docker-compose.yml         # Docker Compose configuration
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```

---

## End-to-End Explanation

### 1. Data Ingestion
- **Purpose**: Populate ChromaDB with documents for retrieval.
- **Process**:
  - Raw data is stored in the `data/` directory.
  - The `ingestion.py` script processes and indexes the data into ChromaDB.

### 2. Query Handling
- **API Endpoints**:
  - `/query`: Accepts a question and returns an answer based on the RAG pipeline.
  - `/chat`: Supports conversational queries with session memory.
- **Pipeline**:
  1. **Retriever**: Fetches relevant documents from ChromaDB.
  2. **Hybrid Search**: Combines BM25 and vector search results.
  3. **Reranker**: Ranks documents based on relevance using a cross-encoder.
  4. **Generator**: Uses the Ollama model to generate a final answer.

### 3. Session Memory
- **Purpose**: Maintain context for conversational queries.
- **Implementation**:
  - `memory.py` manages session data.
  - Previous queries and answers are appended to the context.

### 4. Deployment
- **Dockerized Setup**:
  - The `Dockerfile` defines the application container.
  - `docker-compose.yml` orchestrates the app and ChromaDB services.
- **Steps**:
  1. Build and start the containers: `docker-compose up --build`
  2. Access the API at `http://localhost:8000`.

---

## Key Features
- **Retrieval-Augmented Generation**: Combines retrieval and generation for accurate answers.
- **ChromaDB Integration**: Efficient vector similarity search.
- **Ollama Model**: Lightweight and free LLM for text generation.
- **Scalable Architecture**: Microservices-based design with Docker support.

---

## Libraries and Tools Used

### Programming Language
- **Python 3.9+**: The core language used for development.

### Frameworks and Libraries
- **FastAPI**: For building the RESTful API.
- **Uvicorn**: ASGI server for running the FastAPI application.
- **ChromaDB**: Vector database for similarity search.
- **Transformers**: Hugging Face library for NLP tasks.
- **Sentence-Transformers**: For document reranking and embeddings.
- **Rank-BM25**: BM25 algorithm for keyword-based search.
- **Redis**: Caching layer for improved performance.
- **Python-JOSE**: For JSON Web Token (JWT) handling.
- **Passlib**: For password hashing.
- **Scikit-learn**: For additional machine learning utilities.

### Tools
- **Docker**: Containerization of the application.
- **Docker Compose**: Orchestration of multi-container setups.
- **Prometheus and Grafana**: For monitoring and visualization (optional).
- **Curl**: For testing API endpoints.

### Development Tools
- **VS Code**: Recommended IDE for development.
- **Git**: Version control system.
- **Pytest**: For testing the application.

---

## Getting Started

### Prerequisites
- Docker and Docker Compose installed.
- Python 3.9+ (for local development).

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-repo/NeuroRAG.git
   cd NeuroRAG
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the application:
   ```bash
   docker-compose up --build
   ```

### Testing the API
- Access the OpenAPI docs at `http://localhost:8000/docs`.
- Example query:
  ```bash
  curl -X POST "http://localhost:8000/query" -H "Content-Type: application/json" -d '{"question": "What is RAG?"}'
  ```

---

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for discussion.

---

## License
This project is licensed under the MIT License.