import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# .env ফাইল থেকে API key লোড করা
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Groq client তৈরি
client = Groq(api_key=api_key)

# পেজ সেটআপ
st.set_page_config(page_title="Shahariar AI", page_icon="🤖")
st.title("🤖 Shahariar AI")
st.caption("Powered by Groq")

# চ্যাট হিস্টোরি সংরক্ষণ
if "messages" not in st.session_state:
    st.session_state.messages = []

# আগের মেসেজগুলো দেখানো
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ইউজারের ইনপুট নেওয়া
user_input = st.chat_input("তোমার প্রশ্ন লিখো...")

if user_input:
    # ইউজারের মেসেজ সেভ ও দেখানো
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # AI-এর উত্তর নেওয়া
    with st.chat_message("assistant"):
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.messages
        )
        reply = response.choices[0].message.content
        st.markdown(reply)

    # AI-এর মেসেজ সেভ করা
    st.session_state.messages.append({"role": "assistant", "content": reply})