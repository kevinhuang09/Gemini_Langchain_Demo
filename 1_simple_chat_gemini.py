import os, time
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

gemini_api_key = os.environ.get("GEMINI_API_KEY")

print("① 建立模型中...")
llm = ChatGoogleGenerativeAI(
    model="gemini-flash-latest",
    temperature=0,
    google_api_key = gemini_api_key,
    timeout=60,
    max_retries=2, 
)

print("② 送出問題中（若超過 30 秒會自動報錯）...")
t = time.time()
resp = llm.invoke("用一句話解釋什麼是胜肽（peptide）")
print(f"③ 完成，耗時 {time.time()-t:.1f} 秒\n")

def extract_text(resp):
    """從 Gemini 回應中只抽出純文字，濾掉 signature 等雜訊。"""
    c = resp.content
    # 新版格式：list of dict
    if isinstance(c, list):
        parts = []
        for item in c:
            if isinstance(item, dict) and item.get("type") == "text":
                parts.append(item.get("text", ""))
            elif isinstance(item, str):
                parts.append(item)
        return "".join(parts).strip()
    # 舊版格式：直接就是字串
    return str(c).strip()


print("\nGemini 回答：", extract_text(resp))

