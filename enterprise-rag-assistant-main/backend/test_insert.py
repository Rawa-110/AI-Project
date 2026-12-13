from sqlalchemy.orm import Session

from database import engine
from models import Document, DocumentChunk


def insert_test_data():
    with Session(engine) as session:

        # 1. 创建一份测试文档
        document = Document(
            filename="employee_handbook.pdf",
            file_type="pdf",
            status="processed"
        )

        session.add(document)
        session.flush()

        # 2. 创建两个文本片段
        chunk1 = DocumentChunk(
            document_id=document.id,
            chunk_index=0,
            content="Employees are entitled to 20 days of annual leave."
        )

        chunk2 = DocumentChunk(
            document_id=document.id,
            chunk_index=1,
            content="The standard working week is 40 hours."
        )

        session.add_all([chunk1, chunk2])

        # 3. 保存到数据库
        session.commit()

        print("Test data inserted successfully!")
        print(f"Document ID: {document.id}")


if __name__ == "__main__":
    insert_test_data()