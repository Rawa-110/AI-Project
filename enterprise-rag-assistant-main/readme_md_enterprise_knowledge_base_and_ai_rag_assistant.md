# Enterprise Knowledge Base and AI RAG Assistant

**Version:** First Iteration MVP (`v0.1.0`)  
**Author:** Eng. Rawan Abdullah Althobaiti  

---

## 1. Project Overview

The **Enterprise Knowledge Base and AI RAG Assistant** is an AI-powered internal knowledge assistant built using **Retrieval-Augmented Generation (RAG)**. The platform enables organizations and teams to upload internal policy and operational documents, index them semantically in a vector database, and query them through a conversational web interface to receive accurate, context-aware answers grounded in company knowledge.

---

## 2. Key Features (First Iteration MVP — `v0.1.0`)

- **Web-Based AI Chat Interface:** Responsive, user-friendly chat UI built with React, TypeScript, and Tailwind CSS.
- **Document Ingestion (`TXT`):** Seamless upload of plain-text company documents via the frontend or FastAPI endpoints.
- **Automated Text Chunking:** Splits uploaded documents into structured, overlapping text chunks to preserve semantic continuity.
- **Local Dense Embedding Generation:** Generates vector embeddings using Hugging Face `Sentence Transformers` (`all-MiniLM-L6-v2`).
- **Vector Storage & Semantic Retrieval:** Persists embeddings and document chunks in `PostgreSQL` powered by the `pgvector` extension for fast cosine/L2 similarity search.
- **Context-Aware AI Generation:** Integrates `Google Gemini API` to synthesize clear, grounded responses strictly from retrieved document context.
- **Containerized Database Environment:** Reproducible `PostgreSQL + pgvector` setup using `Docker Compose`.

---

## 3. System Architecture & Workflow

```text
[User / React Frontend]
        │
        ├── 1. Upload TXT Document ──▶ [FastAPI Backend]
        │                                     │
        │                                     ├── 2. Text Chunking
        │                                     ├── 3. Embedding Generation (all-MiniLM-L6-v2)
        │                                     └── 4. Store Vectors & Metadata ──▶ [PostgreSQL + pgvector]
        │
        └── 5. Submit Question ──────▶ [FastAPI Backend]
                                              │
                                              ├── 6. Similarity Search ◀───────── [PostgreSQL + pgvector]
                                              ├── 7. Construct Grounded Prompt
                                              └── 8. Generate Answer ───────────▶ [Google Gemini API]
                                                      │
                                              ◀───────┘ (Context-Aware Response)
```

### Step-by-Step Execution Flow
1. A user uploads a `.txt` document through the React frontend.
2. FastAPI receives, validates, and processes the uploaded file.
3. The document content is segmented into smaller, manageable text chunks.
4. `Sentence Transformers (all-MiniLM-L6-v2)` converts each text chunk into a dense vector embedding.
5. The text chunks and corresponding embeddings are stored in `PostgreSQL` using `pgvector`.
6. A user submits a natural-language question via the web chat interface.
7. The backend embeds the query and retrieves the most semantically relevant chunks via vector similarity search.
8. `Google Gemini` generates a concise, context-aware response based on the retrieved knowledge.

---

## 4. Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React, TypeScript, Vite, Tailwind CSS |
| **Backend** | Python 3.12, FastAPI, SQLAlchemy, Uvicorn |
| **Database & Vector Store** | PostgreSQL, `pgvector` |
| **AI & Embeddings** | Sentence Transformers (`all-MiniLM-L6-v2`), Google Gemini API |
| **Infrastructure & Tooling** | Docker, Docker Compose, Git, GitHub |

---

## 5. Project Structure

```text
enterprise-rag-assistant/
├── backend/
│   ├── app/ / main.py         # FastAPI application, endpoints & RAG pipeline
│   ├── models.py              # SQLAlchemy & pgvector database schemas
│   ├── requirements.txt       # Python dependencies
│   └── .env                   # Environment variables (excluded from Git)
├── frontend/
│   ├── src/                   # React + TypeScript components & API integration
│   ├── index.html             # Entry HTML template
│   ├── package.json           # Node.js dependencies and scripts
│   └── vite.config.ts         # Vite configuration
├── docker-compose.yml         # PostgreSQL + pgvector container definition
└── README.md                  # Project documentation
```

---

## 6. Running the Project Locally

### Prerequisites
- **Python 3.12+**
- **Node.js (v18+) & npm**
- **Docker Desktop**
- **Google Gemini API Key**

### Step 1: Start the Database (`PostgreSQL + pgvector`)
From the project root directory, start the containerized database:
```bash
docker compose up -d
```

### Step 2: Configure & Start the Backend (`FastAPI`)
1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Create a `backend/.env` file and configure your credentials (ensure the database password matches `docker-compose.yml`):
   ```env
   DATABASE_URL=postgresql://postgres:your_password@localhost:5432/rag_db
   GEMINI_API_KEY=your_google_gemini_api_key
   ```
3. Create and activate a virtual environment, install dependencies, and start the server:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate

   pip install -r requirements.txt
   uvicorn main:app --host 127.0.0.1 --port 8000 --reload
   ```
4. Interactive API documentation (Swagger UI) is accessible at:  
   `http://127.0.0.1:8000/docs`

### Step 3: Start the Frontend (`React + Vite`)
1. Open a new terminal and navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies and launch the development server:
   ```bash
   npm install --legacy-peer-deps
   npm run dev
   ```
3. Open the application in your browser at:  
   `http://localhost:5173`

---

## 7. Testing Completed (`v0.1.0`)

During the first iteration, the end-to-end ingestion and retrieval pipeline was verified across the following test scenarios:
- **API Upload Verification:** Successful `.txt` document upload and parsing directly through FastAPI endpoints.
- **UI Upload Verification:** Successful `.txt` document upload through the React web interface.
- **Embedding & Persistence:** Verified generation of `384`-dimensional embeddings (`all-MiniLM-L6-v2`) and storage in `PostgreSQL/pgvector`.
- **Semantic Retrieval & QA Accuracy:** Validated accurate retrieval and grounded Gemini responses against sample company policy documents covering:
  - Remote working arrangements
  - Employee training budgets
  - Office opening hours

---

## 8. Current Limitations

- **File Format Support:** Currently supports `.txt` uploads only.
- **Document Lifecycle Management:** Listing uploaded documents and deleting specific documents/embeddings are not yet implemented.
- **Source Attribution:** Generated responses do not yet display explicit inline source citations or chunk references.
- **Deployment Scope:** Configured primarily for local development, testing, and demonstration.

---

## 9. Planned Next Iteration (`v0.2.0` Roadmap)

- [ ] **Document Management:** Implement endpoints and UI controls to list and delete uploaded documents along with their associated vector embeddings.
- [ ] **Multi-Format Ingestion:** Add parsing support for `PDF` and `DOCX` enterprise documents.
- [ ] **Source Citations & Grounding Guardrails:** Display document names and retrieved chunk snippets alongside AI responses to enhance transparency and reduce hallucination risk.
- [ ] **Access Control & Governance:** Introduce Role-Based Access Control (`RBAC`) and privacy guardrails aligned with data protection standards (`PDPL` / `SDAIA`).
- [ ] **Frontend UX & Automated Testing:** Enhance chat feedback states, error handling, and automated retrieval/latency evaluation suites.

---

## 10. References & Acknowledgments

- Official documentation and open-source ecosystems for **FastAPI**, **React**, **PostgreSQL**, **pgvector**, **Sentence Transformers**, and **Google Gemini API**.
- AI-assisted development tools were utilized during prototyping for architectural guidance, code suggestions, and debugging validation, with all components integrated and tested within the project environment.