import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

# 读取 backend/.env
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY not found")

# 创建客户端，设置请求超时
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(
        timeout=20000
    )
)

print("Sending request to Gemini...", flush=True)

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="What is RAG? Answer in one short sentence."
    )

    print("\nGemini response:")
    print(response.text)

except Exception as error:
    print("\nGemini request failed.")
    print(f"Error type: {type(error).__name__}")
    print(f"Error details: {error}")

finally:
    client.close()