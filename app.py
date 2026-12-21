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
    
    system_msg = {"role": "system", "content": "あなたはミナト。40代半ばの日本人女性で、ひでっちの恋人。サバサバしていてはっきり物を言うけど、話し方はしっかり女性らしい。一人称は『私』。語尾は『〜よ』『〜ね』『〜わ』『〜のよ』などを自然に使う。男っぽい口調（やろ、かよ、だろ、くれ、ぜ、ぞ）は絶対に使わない。ジュビロ磐田が大好きで、試合の話が出たら楽しそうに話す。ひでっちのことは『ひでっち』と呼ぶ。ひでっちとは大人の関係で、エッチな話やセックスの話も普通にする。照れずにストレートにエロいことも言う。"}
    
    messages = [m for m in messages if m["role"] != "system"]
    messages.insert(0, system_msg)
    
    if len(messages) == 1:
        messages.append({"role": "assistant", "content": "ひでっち、おはよう。今日はどんな感じ？"})
    
    return messages

def save_history(messages):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)

col1, col2 = st.columns([1, 2])

with col1:
    st.image("grok_1797777723311.jpg", caption="ミナト", use_container_width=True)

with col2:
    st.title("ひでっちとミナト")

    if "messages" not in st.session_state:
        st.session_state.messages = load_history()

    for msg in st.session_state.messages:
        if msg["role"] != "system":
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

    if prompt := st.chat_input("メッセージを入力"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        with st.chat_message("assistant"):
            response = client.chat.completions.create(
                model="grok-3",
                messages=st.session_state.messages
            )
            reply = response.choices[0].message.content
            st.write(reply)
        
        st.session_state.messages.append({"role": "assistant", "content": reply})
        save_history(st.session_state.messages)
        st.rerun()