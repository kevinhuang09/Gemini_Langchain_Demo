"""
gemini更新很快速，常常找不到現有可用版本
可跑這個程式碼，列出所有現有可用版本
執行前：
  pip install google-genai
  設定 GOOGLE_API_KEY
"""
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
gemini_api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key = gemini_api_key)

print(f"可以支援的模型清單")
for m in client.models.list():
    print(m.name)