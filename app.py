import os
from typing import List

import streamlit as st

from prompts import (
    build_chat_prompt,
    build_resource_prompt,
    build_roadmap_prompt,
)

try:
    from openai import OpenAI
except Exception:  # pragma: no cover
    OpenAI = None


st.set_page_config(page_title="AI Skill Mentor", page_icon="🧠", layout="wide")


def get_api_key() -> str:
    """Return API key from Streamlit secrets or environment.

    Raises:
        RuntimeError: If key is unavailable.
    """
    key = ""
    if "OPENAI_API_KEY" in st.secrets:
        key = st.secrets["OPENAI_API_KEY"]
    if not key:
        key = os.getenv("OPENAI_API_KEY", "")
    if not key:
        raise RuntimeError(
            "OPENAI_API_KEY is not configured. Add it to .streamlit/secrets.toml "
            "or your environment."
        )
    return key


def get_client() -> OpenAI:
    if OpenAI is None:
        raise RuntimeError(
            "OpenAI SDK is not installed. Run: pip install -r requirements.txt"
        )
    return OpenAI(api_key=get_api_key())


def call_llm(prompt: str, model: str = "gpt-4o-mini", temperature: float = 0.4) -> str:
    """Call the LLM with safe defaults and robust fallback parsing."""
    client = get_client()
    response = client.responses.create(
        model=model,
        temperature=temperature,
        input=prompt,
    )
    text = getattr(response, "output_text", "")
    if text:
        return text.strip()

    # Fallback path if SDK shape changes
    chunks: List[str] = []
    for item in getattr(response, "output", []):
        for content in getattr(item, "content", []):
            ctext = getattr(content, "text", "")
            if ctext:
                chunks.append(ctext)
    return "\n".join(chunks).strip()


def init_state() -> None:
    defaults = {
        "roadmap": "",
        "resources": "",
        "progress": {},
        "chat_history": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_state()

st.title("🧠 AI Skill Mentor")
st.caption("A lightweight learning mentor for building any skill step-by-step.")

with st.sidebar:
    st.header("Settings")
    model_name = st.selectbox("Model", ["gpt-4o-mini", "gpt-4.1-mini", "gpt-4.1"])
    temperature = st.slider("Creativity", 0.0, 1.0, 0.4, 0.1)

skill = st.text_input("What skill do you want to learn?", placeholder="e.g., Python for data analysis")
col1, col2 = st.columns(2)

with col1:
    if st.button("Generate Roadmap", use_container_width=True):
        if not skill.strip():
            st.warning("Please enter a skill first.")
        else:
            with st.spinner("Building your roadmap..."):
                try:
                    st.session_state.roadmap = call_llm(
                        build_roadmap_prompt(skill),
                        model=model_name,
                        temperature=temperature,
                    )
                except Exception as exc:
                    st.error(f"Could not generate roadmap: {exc}")

with col2:
    if st.button("Find Resources", use_container_width=True):
        if not skill.strip():
            st.warning("Please enter a skill first.")
        else:
            with st.spinner("Curating quality resources..."):
                try:
                    st.session_state.resources = call_llm(
                        build_resource_prompt(skill),
                        model=model_name,
                        temperature=temperature,
                    )
                except Exception as exc:
                    st.error(f"Could not fetch resources: {exc}")

st.divider()

left, right = st.columns([3, 2])

with left:
    st.subheader("📍 Learning Roadmap")
    if st.session_state.roadmap:
        st.markdown(st.session_state.roadmap)

        st.markdown("### ✅ Progress Tracker")
        lines = [
            l.strip("- ").strip()
            for l in st.session_state.roadmap.splitlines()
            if l.strip().startswith("-")
        ]
        if lines:
            for step in lines:
                key = f"progress_{step}"
                checked = st.checkbox(step, key=key)
                st.session_state.progress[step] = checked

            completed = sum(st.session_state.progress.values())
            total = len(lines)
            st.progress(0 if total == 0 else completed / total)
            st.caption(f"{completed}/{total} roadmap tasks completed")
    else:
        st.info("Generate a roadmap to begin your learning journey.")

with right:
    st.subheader("📚 Curated Resources")
    if st.session_state.resources:
        st.markdown(st.session_state.resources)
    else:
        st.info("Click 'Find Resources' to get tutorials, courses, and videos.")

st.divider()
st.subheader("💬 Ask Your Mentor")

user_q = st.text_input("Ask a question about your skill", key="user_q")
if st.button("Ask", use_container_width=True):
    if not user_q.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):
            try:
                answer = call_llm(
                    build_chat_prompt(skill=skill or "general learning", question=user_q),
                    model=model_name,
                    temperature=temperature,
                )
                st.session_state.chat_history.append((user_q, answer))
            except Exception as exc:
                st.error(f"Could not answer question: {exc}")

for q, a in reversed(st.session_state.chat_history):
    with st.chat_message("user"):
        st.write(q)
    with st.chat_message("assistant"):
        st.write(a)
