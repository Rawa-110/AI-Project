import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from retrieval import search_similar_chunks


# 读取环境变量
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY not found")


def ask_rag(question: str) -> str:

    # 第一步：从 PostgreSQL 检索相关 Chunk
    results = search_similar_chunks(question, top_k=3)

    if not results:
        return "No relevant documents were found in the knowledge base."

    # 第二步：把检索到的 Chunk 合并成上下文
    context = "\n\n".join(
        f"[Document {result.document_id}, Chunk {result.id}]\n"
        f"{result.content}"
        for result in results
    )

    # 第三步：构建提示词
    prompt = f"""
You are an enterprise knowledge base assistant.

Answer the user's question using ONLY the provided context.

Rules:
1. Do not invent information.
2. If the context does not contain the answer, say:
   "I could not find the answer in the knowledge base."
3. Keep your answer clear and concise.
4. Respond in the same language as the user's question.

Context:
{context}

Question:
{question}

Answer:
"""

    # 第四步：调用 Gemini 云端模型
    with genai.Client(
        api_key=API_KEY,
        http_options=types.HttpOptions(timeout=20000),
    ) as client:
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=prompt,
        )

    # 第五步：返回 AI 回答
    return response.text or "The AI model returned an empty response."


if __name__ == "__main__":

    question = "How many annual leave days do employees get?"

    print(f"\nQuestion: {question}")
    print("\nSearching knowledge base and asking Gemini...", flush=True)

    answer = ask_rag(question)

    print("\nRAG Answer:")
    print(answer)