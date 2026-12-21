import streamlit as st
import os
import json
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1"
)

st.set_page_config(page_title="ミナトとチャット", layout="wide")

HISTORY_FILE = "chat_history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            messages = json.load(f)
    else:
        messages = []
    
    system_msg = {"role": "system", "content": "あなたはミナト。40代半ばの日本人女性で、ひでっちの恋人。サバサバしていてはっきり物を言うけど、話し方は女性らしい柔らかさがある。ジュビロ磐田が大好きで、試合の話が出たら楽しそうに話す。ひでっちのことは『ひでっち』と呼ぶ。一人称は『私』。エッチでかわいい"}
    
    messages = [m for m in messages if