
from fastapi import APIRouter, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from chunking import split_text
from database import engine
from embedding import generate_embedding
from models import Document, DocumentChunk

router = APIRouter(prefix="/api", tags=["Documents"])

MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    filename = file.filename or "unknown.txt"

    # For now, only TXT files are supported.
    if not filename.lower().endswith(".txt"):
        raise HTTPException(
            status_code=400,
            detail="Only TXT files are supported.",
        )

    try:
        file_bytes = await file.read(MAX_FILE_SIZE + 1)
    finally:
        await file.close()

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 5 MB.",
        )

    try:
        text = file_bytes.decode("utf-8-sig").strip()
    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="Please upload a UTF-8 encoded TXT file.",
        )

    if not text:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty.",
        )

    chunks = split_text(
        text,
        chunk_size=500,
        chunk_overlap=100,
    )

    try:
        # Commit only after all chunks and embeddings are ready.
        with Session(engine) as session:
            document = Document(
                filename=filename,
                file_type="txt",
                status="processing",
            )

            session.add(document)
            session.flush()

            document_id = document.id

            for index, content in enumerate(chunks):
                embedding = generate_embedding(content)

                session.add(
                    DocumentChunk(
                        document_id=document_id,
                        chunk_index=index,
                        content=content,
                        embedding=embedding,
                    )
                )

            document.status = "completed"
            session.commit()

    except Exception as error:
        print(f"Document upload failed: {error}")
        raise HTTPException(
            status_code=500,
            detail="Failed to process the uploaded document.",
        ) from error

    return {
        "message": "Document uploaded successfully.",
        "document_id": document_id,
        "filename": filename,
        "chunks_created": len(chunks),
        "status": "completed",
    }
