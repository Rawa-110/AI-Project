import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

# 读取 API Key
load_dotenv(Path(__file__).resolve().parent / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY not found")

# 创建客户端，并设置请求超时为 15 秒
client = genai.Client(
    api_key=api_key,
    http_options={"timeout": 15000},
)

print("Fetching available Gemini models...", flush=True)

try:
    for model in client.models.list():
        if (
    "generateContent" in (model.supported_actions or [])
    and "flash" in model.name.lower()
    and "tts" not in model.name.lower()
):
            print(model.name)

    print("\nModel list completed!")

except Exception as error:
    print(f"\nError: {type(error).__name__}")
    print(error)