# Gemini + LangChain 最簡範例

用 Google Gemini API 當大腦，透過 LangChain 呼叫。純示範能跑，與效能無關。

## ⚠️ 重要：模型名稱會被淘汰

Gemini 模型有生命週期，舊的會被下架：
- `gemini-1.5-flash` → 2025/9 已退役（呼叫會 404 NOT_FOUND）
- `gemini-2.0-flash` → 2026/6 已關閉（呼叫會 429 / 配額 0）

**本範例目前使用 `gemini-2.5-flash`（2026 年中可用、免費層支援）。**

若某天又出現 404，先跑 `python 0_list_models.py` 查你帳號現在能用哪些模型，
再把 .py 裡的 `model="..."` 換成清單裡的名稱即可。

## 1. 安裝

```bash
pip install -r requirements.txt
```

## 2. 拿免費 API Key

https://aistudio.google.com/apikey → 「Create API key」→ 複製，
貼進各 .py 檔裡 `os.environ.setdefault("GOOGLE_API_KEY", "...")` 那行。

## 3. 執行（建議照順序）

```bash
python 0_list_models.py       # 先查：我帳號現在能用哪些模型
python 1_simple_chat.py       # 最簡單：直接問 Gemini 一句話
python 2_agent_with_tool.py   # 進階：Gemini 當 Agent 大腦 + 一個工具
```

## 檔案說明

| 檔案 | 內容 |
|------|------|
| `0_list_models.py` | 列出你這把 key 目前可用的模型（遇到 404 先跑這支） |
| `1_simple_chat.py` | 最小範例：LangChain 呼叫 Gemini 問答 |
| `2_agent_with_tool.py` | Gemini 當大腦的 ReAct Agent + 一個自訂工具 |

## 對照你原本的專案

原本 `agent/core.py`：
```python
from langchain_community.chat_models import ChatOllama
llm = ChatOllama(model="llama3.1:8b", temperature=0)
```
換成 Gemini：
```python
from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
```
tools、server、預測模型全部不用動，只有「大腦」從本地 Ollama 換成雲端 Gemini。
