import os
from groq import Groq
import streamlit as st

client = Groq(
    api_key=st.secrets["GROQ_API_KEY"],
)


def run_query(prompt: str):
    if not prompt.strip():
        st.warning("Please enter some text first.")
        return

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model="openai/gpt-oss-120b",
    )
    st.markdown(chat_completion.choices[0].message.content)


txt = st.text_area("Text to AI")
if st.button("Run Query"):
    run_query(txt)