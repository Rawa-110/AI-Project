from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from embedding import generate_embedding
from models import DocumentChunk


def search_similar_chunks(
    question: str,
    top_k: int = 3
):
    # 1. 把用户问题转换成 384 维向量
    question_vector = generate_embedding(question)

    # 2. 计算问题向量与文档向量的余弦距离
    distance = DocumentChunk.embedding.cosine_distance(
        question_vector
    )

    # 3. 按距离从小到大排序，取最相关的 Chunk
    statement = (
        select(
            DocumentChunk.id,
            DocumentChunk.document_id,
            DocumentChunk.content,
            distance.label("distance")
        )
        .where(DocumentChunk.embedding.is_not(None))
        .order_by(distance)
        .limit(top_k)
    )

    with Session(engine) as session:
        results = session.execute(statement).all()

    return results


if __name__ == "__main__":
    question = "How many annual leave days do employees get?"

    print(f"\nQuestion: {question}")
    print("\nSearching for relevant chunks...")

    results = search_similar_chunks(question, top_k=3)

    for index, result in enumerate(results, start=1):
        print(f"\n--- Result {index} ---")
        print(f"Chunk ID: {result.id}")
        print(f"Document ID: {result.document_id}")
        print(f"Cosine distance: {result.distance:.4f}")
        print(f"Content: {result.content}")