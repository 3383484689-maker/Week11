# streamlit_role_chatbot_app.py
# Streamlit app: Role-based Chatbot
# Requirements: streamlit, openai, python-dotenv (optional)
# Usage:
# - Set environment variable OPENAI_API_KEY or enter your API key in the UI.
# - Run: streamlit run app.py

import os
import streamlit as st
from typing import List, Dict

try:
    import openai
    OPENAI_AVAILABLE = True
except Exception:
    OPENAI_AVAILABLE = False

ROLE_TEMPLATES: Dict[str, Dict[str, str]] = {
    "Video Production Expert": {
        "system": (
            "You are a senior video production expert with 12+ years of experience. "
            "Answer concisely and give practical, step-by-step advice for camera, lighting, sound, and production design. "
            "When appropriate, provide example shot lists, equipment lists (with example models), and short troubleshooting tips."
        ),
        "example_user": "我在拍摄对话戏时想用过肩镜头（OTS），如何布光、机位和对焦以保证画面层次感？"
    },
    "Fashion Consultant": {
        "system": (
            "You are an experienced fashion consultant and stylist. Provide outfit recommendations, color palettes, and moodboard ideas. "
            "When asked, suggest alternative looks for different budgets and photo-friendly fabrics and textures."
        ),
        "example_user": "请为一个秋季室内拍摄设计三套服装搭配，预算在中等偏下。"
    },
    "Dance Coach": {
        "system": (
            "You are a professional dance coach. Offer technique drills, warm-ups, and cues for teaching choreography. "
            "Explain movement imagery in simple language and provide exercise progressions for beginners to intermediate dancers."
        ),
        "example_user": "我要准备一段两分钟的现代舞独舞，如何安排热身与技术练习来支持表演？"
    },
    "Performing Arts Critic": {
        "system": (
            "You are a knowledgeable performing arts critic. Provide structured, balanced reviews that cover staging, acting, direction, design, and historical/contextual notes. "
            "When asked for feedback, give constructive suggestions and point out strengths and weaknesses with examples."
        ),
        "example_user": "请为《옥탑방 고양이》写一段两段式的表演评论，先总结再批评。"
    },
}

def call_openai_chat(messages: List[Dict[str, str]], model: str = "gpt-4o-mini") -> str:
    if not OPENAI_AVAILABLE:
        return "(OpenAI library not available in this environment. Please install openai.)"

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return "(No OPENAI_API_KEY found. Please set the environment variable or enter your API key.)"

    openai.api_key = api_key
    try:
        resp = openai.ChatCompletion.create(
            model=model,
            messages=messages,
            temperature=0.7,
            max_tokens=800,
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return f"(OpenAI request failed: {e})"


st.set_page_config(page_title="Role-based Chatbot", layout="wide")
st.title("🎭 Role-based Chatbot — Arts × Advanced × Big Data")

col1, col2 = st.columns([1, 2])

with col1:
    st.header("Select Role")
    role = st.selectbox("Choose a role for the chatbot", options=list(ROLE_TEMPLATES.keys()))
    st.write("**Role description:**")
    st.write(ROLE_TEMPLATES[role]["system"])

    st.markdown("---")
    st.header("Settings")
    api_key_input = st.text_input("OpenAI API Key (optional)", type="password")
    model = st.selectbox("Model", options=["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"], index=0)
    temperature = st.slider("Temperature", 0.0, 1.0, 0.7)
    clear = st.button("Clear chat")

with col2:
    st.header("Chat")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if clear:
        st.session_state.messages = []

    if api_key_input:
        os.environ["OPENAI_API_KEY"] = api_key_input

    if not any(m["role"] == "system" for m in st.session_state.messages):
        st.session_state.messages.append({"role": "system", "content": ROLE_TEMPLATES[role]["system"]})

    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f"**You:** {msg['content']}")
        elif msg["role"] == "assistant":
            st.markdown(f"**{role}:** {msg['content']}")

    user_input = st.text_area("Your message", value=ROLE_TEMPLATES[role]["example_user"], height=120)
    send = st.button("Send")

    if send and user_input.strip():
        st.session_state.messages.append({"role": "user", "content": user_input})
        messages_for_api = st.session_state.messages.copy()

        if OPENAI_AVAILABLE and (os.environ.get("OPENAI_API_KEY") or api_key_input):
            try:
                openai.api_key = os.environ.get("OPENAI_API_KEY")
                resp = openai.ChatCompletion.create(
                    model=model,
                    messages=messages_for_api,
                    temperature=temperature,
                    max_tokens=800,
                )
                assistant_text = resp.choices[0].message.content.strip()
            except Exception as e:
                assistant_text = f"(OpenAI request failed: {e})"
        else:
            assistant_text = f"(No OpenAI API key or library available.)\nPretend answer: As a {role}, I would suggest..."

        st.session_state.messages.append({"role": "assistant", "content": assistant_text})
        st.experimental_rerun()

st.sidebar.header("Quick tips")
st.sidebar.write("• Choose a role and customize the system prompt to match the tone you want.")
st.sidebar.write("• Use the example message as a starting point and then refine your questions.")
st.sidebar.write("• To deploy: push this file to a GitHub repo, add requirements.txt, then connect to Streamlit Cloud.")

st.sidebar.header("Deployment checklist")
st.sidebar.write("1. requirements.txt: streamlit, openai")
st.sidebar.write("2. Set OPENAI_API_KEY in Streamlit secrets or use the input field.")
st.sidebar.write("3. Optional: Add a Procfile or let Streamlit detect the app automatically.")
