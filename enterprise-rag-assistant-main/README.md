# Enterprise Knowledge Base and AI RAG Assistant

Final Year Project – First Iteration MVP (v0.1.0)

## Project Overview

This project aims to develop an AI-powered enterprise knowledge base assistant using Retrieval-Augmented Generation (RAG).

The system allows users to upload company documents and ask questions about their contents. Relevant information is retrieved from a vector database and provided to an AI model to generate context-aware answers.

## Technologies Used

**Frontend**
- React
- TypeScript
- Vite
- Tailwind CSS

**Backend**
- Python
- FastAPI
- SQLAlchemy

**Database and AI**
- PostgreSQL
- pgvector
- Sentence Transformers (`all-MiniLM-L6-v2`)
- Google Gemini API

**Development Tools**
- Docker
- Git and GitHub

## Features Implemented in First Iteration

- Web-based AI chat interface
- TXT document upload
- Automatic document text chunking
- Document embedding generation
- Vector storage using PostgreSQL and pgvector
- Semantic retrieval of relevant document content
- AI-generated answers based on retrieved knowledge

## System Workflow

1. A user uploads a TXT document through the React frontend.
2. FastAPI receives and processes the uploaded document.
3. The document text is divided into smaller chunks.
4. Sentence Transformers generates embeddings for the chunks.
5. The embeddings and text are stored in PostgreSQL using pgvector.
6. A user submits a question through the chat interface.
7. The system retrieves relevant chunks using vector similarity search.
8. Gemini generates an answer based on the retrieved information.

## Running the Project Locally

### Prerequisites

- Python 3.12
- Node.js and npm
- Docker Desktop
- A Google Gemini API key

### 1. Start the database

From the project root directory:

bash
docker compose up -d


### 2. Configure the backend

Create a `backend/.env` file containing the required environment variables:
env
DATABASE_URL
GEMINI_API_KEY

Replace the placeholder values with your own credentials. The database password must match the configuration in `docker-compose.yml`.

### 3. Start the backend

From the `backend` directory, activate a Python virtual environment and install dependencies:
bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000

FastAPI documentation is available at:

`http://127.0.0.1:8000/docs`

### 4. Start the frontend

From the `frontend` directory:
bash
npm install
npm run dev

Open:

`http://localhost:5173`

## Testing Completed

During the first iteration, the following functionality was tested:

- Successful TXT document upload through FastAPI.
- Successful TXT document upload through the React interface.
- Successful generation and storage of document embeddings.
- Successful retrieval of information from uploaded company policy documents.
- Correct AI responses to questions about remote working arrangements, employee training budgets, and office opening hours.

## Current Limitations

- Only TXT files are supported for document uploads.
- Document listing and deletion are not yet implemented.
- AI responses do not yet display source citations.
- The system is currently intended for local development and demonstration.

## Planned Next Iteration

- Add document management features.
- Support PDF document uploads.
- Display source references in AI responses.
- Improve the frontend user experience.
- Extend testing and error handling.

## AI Usage and References

AI-assisted tools, including ChatGPT, were used during development for guidance, code suggestions, and debugging support. The implementation was tested and integrated into the project.

The project also uses official documentation and libraries associated with FastAPI, React, PostgreSQL, pgvector, Sentence Transformers, and Google Gemini.

## Project Status

**First Iteration MVP – v0.1.0**

The basic document upload and RAG question-answering workflow has been implemented and tested successfully.