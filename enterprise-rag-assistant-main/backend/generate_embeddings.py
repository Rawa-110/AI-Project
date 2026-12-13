from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from models import DocumentChunk
from embedding import generate_embedding


def generate_missing_embeddings():
    with Session(engine) as session:

        # 找出还没有向量的 Chunk
        chunks = session.scalars(
            select(DocumentChunk).where(
                DocumentChunk.embedding.is_(None)
            )
        ).all()

        print(f"Chunks needing embeddings: {len(chunks)}")

        if not chunks:
            print("All chunks already have embeddings.")
            return

        # 为每个 Chunk 生成向量
        for chunk in chunks:
            vector = generate_embedding(chunk.content)

            chunk.embedding = vector

            print(
                f"Chunk {chunk.id}: "
                f"generated {len(vector)} dimensions"
            )

        # 将所有向量保存到数据库
        session.commit()

        print("All embeddings saved successfully!")


if __name__ == "__main__":
    generate_missing_embeddings()