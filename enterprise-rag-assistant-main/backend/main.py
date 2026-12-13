from upload import router as upload_router
from pydantic import BaseModel, Field
from fastapi import HTTPException
from rag import ask_rag
from sqlalchemy import text
from database import engine
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Enterprise Knowledge Base and AI RAG Assistant",
    description="Final Year Project - RAG-based Enterprise Knowledge Base",
    version="1.0.0"
)

for route in upload_router.routes:
    app.router.routes.append(route)
# 允许 React 前端访问 FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Enterprise RAG Assistant Backend Running",
        "status": "success"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/api/status")
def api_status():
    return {
        "project": "Enterprise Knowledge Base and AI RAG Assistant",
        "backend": "FastAPI",
        "status": "connected",
        "message": "Frontend and backend connection successful!"
    }
@app.get("/api/db-health")
def database_health():
    try:
        with engine.connect() as connection:
            database_name = connection.execute(
                text("SELECT current_database()")
            ).scalar_one()

            vector_version = connection.execute(
                text(
                    "SELECT extversion FROM pg_extension "
                    "WHERE extname = 'vector'"
                )
            ).scalar_one_or_none()

        return {
            "status": "connected",
            "database": database_name,
            "pgvector_version": vector_version,
        }

    except Exception:
        return {
            "status": "disconnected",
            "message": "Database connection failed",
        }
# Request data structure
class ChatRequest(BaseModel):
    question: str = Field(min_length=1)


# Response data structure
class ChatResponse(BaseModel):
    answer: str


# RAG Chat API
@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        answer = ask_rag(request.question)

        return ChatResponse(answer=answer)

    except Exception as error:
        print(f"RAG error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Failed to generate an AI answer."
        )
