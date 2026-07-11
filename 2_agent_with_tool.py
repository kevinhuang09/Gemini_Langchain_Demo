# -*- coding: utf-8 -*-
import os, warnings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

warnings.filterwarnings("ignore")

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0)

@tool
def hemo_predictor_tool(sequence: str) -> str:
    """預測胜肽序列的溶血性，輸入胺基酸序列字串，回傳預測結果。"""
    return f"序列 {sequence} 的溶血性預測：低風險（機率 0.12）"

@tool
def adder(a : int, b : int) -> int:
    """this tool will add two numbers, and return the total result."""
    return a + b

# @tool
# def adder(a: int, b: int) -> int:
#     """把兩個整數相加，回傳總和。"""
#     return a + b

tools = [hemo_predictor_tool, adder]
agent = create_react_agent(llm, tools)

def get_text(content):
    if isinstance(content, list):
        return "".join(p.get("text", "") for p in content if isinstance(p, dict))
    return content

if __name__ == "__main__":
    result = agent.invoke({"messages": [("user", "help count 2 plus 5")]})

    print("=== 使用的工具 ===")
    used = False
    for m in result["messages"]:
        for call in getattr(m, "tool_calls", None) or []:
            used = True
            print(f"🔧 {call['name']}  參數={call['args']}")
    if not used:
        print("（沒用到任何工具）")

    print("\n=== 最終回答 ===")
    print(get_text(result["messages"][-1].content))
