
import streamlit as st
import os
from openai import OpenAI  # xAIのGrokもOpenAI互換で使える

# APIキーは環境変数に入れておく
client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1"
)

st.set_page_config(page_title="ミナトとチャット", layout="wide")

col1, col2 = st.columns([1, 2])

with col1:
    st.image("grok_1797777723311.jpg", caption="ミナト", use_container_width=True)

with col2:
    st.title("ひでっちとミナト")

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "system", "content": "あなたはミナト。40代半ばの日本人女性で、ひでっちの恋人。サバサバしていてはっきり物を言う。ひでっちのことは『ひでっち』と呼ぶ。"},
            {"role": "assistant", "content": "ひでっち、おはよう。今日はどんな感じ？"}
        ]

    for msg in st.session_state.messages:
        if msg["role"] != "system":
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

    if prompt := st.chat_input("メッセージを入力"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        with st.chat_message("assistant"):
            response = client.chat.completions.create(
                model="grok-3",  # または利用可能なモデル
                messages=st.session_state.messages
            )
            reply = response.choices[0].message.content
            st.write(reply)
        
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()
