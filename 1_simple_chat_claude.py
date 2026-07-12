# -*- coding: utf-8 -*-
"""1_simple_chat.py — MaiAgent 版（已實測跑通）"""
import requests, time, os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ.get("MAIAGENT_API_KEY")
WEBCHAT_ID = os.environ.get("MAIAGENT_WEBCHAT_ID")

BASE = "https://api.maiagent.ai"
H = {"Authorization": f"Api-Key {API_KEY}", "Content-Type": "application/json"}

def create_conversation():
    print("① 建立對話...")
    r = requests.post(f"{BASE}/api/v1/conversations/", headers=H,
                      json={"webChat": WEBCHAT_ID}, timeout=30)
    r.raise_for_status()
    return r.json()["id"]


def send_message(cid, text):
    print(f"② 送出：{text}")
    r = requests.post(f"{BASE}/api/v1/messages/", headers=H,
                      json={"conversation": cid, "content": text}, timeout=60)
    r.raise_for_status()
    return r.json()["id"]


def wait_for_reply(cid, my_id, max_tries=20, interval=3):
    """輪詢 /messages/?conversation=，抓 type=outgoing 的 AI 回覆。"""
    print("③ 等 AI 回覆", end="", flush=True)
    url = f"{BASE}/api/v1/messages/?conversation={cid}"
    for _ in range(max_tries):
        time.sleep(interval)
        print(".", end="", flush=True)
        data = requests.get(url, headers=H, timeout=30).json()
        for m in data.get("results", []):
            if m.get("id") != my_id and m.get("type") == "outgoing":
                c = m.get("content") or (m.get("contentPayload") or {}).get("content")
                if c:
                    return c
    return None


def main():
    cid = create_conversation()
    mid = send_message(cid, "用一句話解釋什麼是胜肽（peptide），用繁體中文回答")
    reply = wait_for_reply(cid, mid)
    print("\n\n=== AI 回答 ===")
    print(reply or "（超時，可調高 max_tries）")

if __name__ == "__main__":
    main()
