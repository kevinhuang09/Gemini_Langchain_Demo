"""
小工具：列出「你這把 API Key」目前實際可用的 Gemini 模型。
以後再遇到 404 NOT_FOUND（模型被淘汰）時，先跑這支，
就能知道現在該填哪個 model 名稱，不用猜。

執行前：
  pip install google-genai
  設定 GOOGLE_API_KEY
"""
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
gemini_api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key = gemini_api_key)

print("=== 你這把 API Key 目前可用、且支援 generateContent 的模型 ===\n")
for m in client.models.list():
    actions = getattr(m, "supported_actions", None) or []
    if "generateContent" in actions:
        print(" ", m.name)
