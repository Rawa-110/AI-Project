from sqlalchemy.orm import Session

from database import engine
from models import Document, DocumentChunk
from chunking import split_text


def save_document_with_chunks():
    # 1. 模拟一份较长的企业文档
    sample_text = (
        "Employees are entitled to 20 days of annual leave. "
        "The standard working week is 40 hours. "
        "The company provides training opportunities. "
        "All employees must follow information security policies. "
    ) * 5

    # 2. 自动分割文本
    chunks = split_text(
        sample_text,
        chunk_size=120,
        chunk_overlap=20
    )

    # 3. 保存文档和文本片段
    with Session(engine) as session:
        document = Document(
            filename="auto_chunk_test.txt",
            file_type="txt",
            status="processed"
        )

        session.add(document)
        session.flush()

        for index, content in enumerate(chunks):
            chunk = DocumentChunk(
                document_id=document.id,
                chunk_index=index,
                content=content
            )
            session.add(chunk)

        session.commit()

        print("Document saved successfully!")
        print(f"Document ID: {document.id}")
        print(f"Total chunks saved: {len(chunks)}")


if __name__ == "__main__":
    save_document_with_chunks()