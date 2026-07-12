# Gemini + LangChain 最簡範例

用 **Google Gemini API** 當大腦，透過 **LangChain** 呼叫。
這是一組給初學者的「能跑起來」示範專案，重點在於**跑通流程**（純示範，與效能調校無關）。

---

## 📁 專案結構

```
Gemini_Langchain_Demo/
├── 0_list_models.py          # 列出你的 API Key 目前能用的所有模型
├── 1_simple_chat_gemini.py   # 最簡單：直接問 Gemini 一句話
├── 1_simple_chat_claude.py   # 用 MaiAgent API 對話（不走 Google）
├── 2_agent_with_tool.py      # 進階：Gemini 當 Agent 大腦 + 自訂工具
├── requirements.txt          # 相依套件清單
├── .env                      # 放你的 API Key（★不會上傳到 GitHub）
├── .env.example              # API Key 範本（給別人看格式用）
├── .gitignore                # 忽略 .env 等敏感檔
└── README.md                 # 就是這份說明
```

| 檔案 | 用途 | 用哪個服務 |
|------|------|-----------|
| `0_list_models.py` | 列出你的 Key 現在**實際能用**的模型清單。遇到 404 / 模型淘汰時先跑這支 | Google Gemini |
| `1_simple_chat_gemini.py` | 最基本範例：問 Gemini 一句話、印出回答 | Google Gemini |
| `1_simple_chat_claude.py` | 改走 **MaiAgent** 對話式 API，避開 Google 的配額 / 503 問題 | MaiAgent |
| `2_agent_with_tool.py` | 進階：Gemini 當大腦，掛上「溶血性預測」與「加法」兩個工具，示範 ReAct Agent | Google Gemini |

---

## 🚀 快速開始（4 步驟）

### 步驟 1：環境 & 安裝相依套件

```bash
conda create -n gemini_langchain_env python=3.11.0
conda activate gemini_langchain_env
pip install -r requirements.txt
```

> requirements.txt 至少包含：
> `langchain`、`langchain-google-genai`、`langgraph`、`google-genai`、`python-dotenv`、`requests`

### 步驟 2：取得免費 API Key

1. 前往 [Google AI Studio → Create API key](https://aistudio.google.com/apikey)
2. 點 **「Create API key」**
3. 複製產生的字串（**`AIzaSy` 開頭**，純英數字）
4. 免費層每天有額度，自己研究、練習夠用

### 步驟 3：把 API Key 放進 `.env`（★重點）

在專案根目錄建立一個名為 `.env` 的檔案，內容如下：

```dotenv
# Google Gemini（給 0_list_models / 1_simple_chat_gemini / 2_agent_with_tool 用）
GOOGLE_API_KEY=AIzaSy你的真正KEY

# MaiAgent（只有 1_simple_chat_claude 用得到，沒有可略過）
MAIAGENT_API_KEY=你的MaiAgent_API_KEY
MAIAGENT_WEBCHAT_ID=你的WebChat_UUID
```

> ⚠️ 注意：`=` 兩邊**不要加空格**、值**不要加引號**。

### 步驟 4：執行

```bash
python 0_list_models.py            # 先確認有哪些模型可用
python 1_simple_chat_gemini.py     # 問 Gemini 一句話
python 2_agent_with_tool.py        # Gemini 當 Agent + 工具
```

---

## 🔑 API Key 是怎麼被讀到的？（重要觀念）

這個專案**絕不把 Key 寫死在程式碼裡**，而是統一放在 `.env`，靠 `python-dotenv` 載入。有兩種讀取方式：

### 方式 A：SDK 自動讀取（Gemini 官方套件）

`ChatGoogleGenerativeAI` 會**自動**去環境變數找名叫 `GOOGLE_API_KEY` 的值，所以程式碼裡連提都不用提：

```python
from dotenv import load_dotenv
load_dotenv()                                   # 把 .env 載入環境變數

llm = ChatGoogleGenerativeAI(model="gemini-flash-latest")
#  ↑ 沒傳 api_key，SDK 自動抓 GOOGLE_API_KEY
```

> 前提：`.env` 裡的名字**必須**叫 `GOOGLE_API_KEY`（全大寫、底線），且一定要先呼叫 `load_dotenv()`。

### 方式 B：手動讀取（名字不同，或手寫 requests 時）

如果你的 `.env` 名字不是 `GOOGLE_API_KEY`，就用 `os.environ.get(...)` 自己撈出來、手動塞進去：

```python
import os
from dotenv import load_dotenv
load_dotenv()

my_key = os.environ.get("GEMINI_API_KEY")       # 名字對到你 .env 寫的
llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", google_api_key=my_key)
```

`1_simple_chat_claude.py`（MaiAgent 版）因為是手寫 `requests`，也用方式 B：

```python
API_KEY    = os.environ.get("MAIAGENT_API_KEY")
WEBCHAT_ID = os.environ.get("MAIAGENT_WEBCHAT_ID")
H = {"Authorization": f"Api-Key {API_KEY}", "Content-Type": "application/json"}
```

### 讀取流程圖

```
.env 檔  ──load_dotenv()──▶  環境變數(os.environ)  ──▶  程式使用
GOOGLE_API_KEY=...              GOOGLE_API_KEY            自動 or os.environ.get()
```

**一句話：名字對就自動，名字不對就手動撈手動塞。**

---

## 🧠 核心程式碼對照

`1_simple_chat_gemini.py` 的精髓，就是把本地 Ollama 換成雲端 Gemini：

```python
llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0)
```

`2_agent_with_tool.py` 則多示範「Gemini 當大腦 + 掛工具」的 ReAct Agent：

```python
@tool
def hemo_predictor_tool(sequence: str) -> str:
    """預測胜肽序列的溶血性。"""
    return f"序列 {sequence} 的溶血性預測：低風險（機率 0.12）"

@tool
def adder(a: int, b: int) -> int:
    """把兩個整數相加。"""
    return a + b

agent = create_react_agent(llm, [hemo_predictor_tool, adder])
result = agent.invoke({"messages": [("user", "help count 2 plus 5")]})
```

之後要接真正的預測服務，只要把 `@tool` 函式裡的假回傳，換成去打你自己的 server API 即可。

---

## 🩹 常見錯誤排查

| 錯誤訊息 | 真正原因 | 解法 |
|---------|---------|------|
| `404 NOT_FOUND` | 模型名稱不存在或**已退役** | 跑 `0_list_models.py` 看清單，換成活著的模型 |
| `429 RESOURCE_EXHAUSTED, limit: 0` | 該模型已關閉 / 沒配額 | 換 `gemini-flash-latest`（別名，不會過期） |
| `not available to new users` | 舊模型不再開放新帳號 | 換 `gemini-flash-latest` |
| `503 UNAVAILABLE` | Google 伺服器忙（**不是你的錯**） | 等 1～2 分鐘重跑，或加自動重試 |
| `504` | 連線逾時 | 加大 `timeout`，或檢查網路 |
| `400 Bad Request` (MaiAgent) | 送出的欄位 / ID 不對 | 確認 `WEBCHAT_ID` 存在、欄位名正確 |
| Key 讀不到 / `None` | 忘了 `load_dotenv()` 或 `.env` 名字不對 | 確認有呼叫 `load_dotenv()`、名字拼寫一致 |

> 💡 **推薦模型**：`gemini-flash-latest` 是**別名**，永遠指向 Google 當下最新的 flash 模型，最不會遇到淘汰 / 404 問題。

---

## 🔒 安全提醒（務必遵守）

- ✅ **Key 只放 `.env`**，`.env` 已被 `.gitignore` 忽略，不會上傳 GitHub
- ✅ `.env.example` 只放**假值 / 佔位字**，給別人看格式用
- ❌ **絕不**把 Key 寫死在 `.py` 或貼進任何公開場合
- ⚠️ 一旦 Key 曾經外洩（推上 GitHub、貼進聊天），請立刻到 [AI Studio](https://aistudio.google.com/apikey) **停用舊 Key、重新產生新的**

`.gitignore` 建議內容：

```gitignore
.env
__pycache__/
*.pyc
.venv/
venv/
```

---

## 📄 授權

僅供學習與示範使用。