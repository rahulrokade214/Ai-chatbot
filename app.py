import streamlit as st
import requests
import json
from openai import OpenAI

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .stChatMessage { border-radius: 12px; padding: 8px; }
    .sidebar .stRadio label { font-weight: 600; }
</style>
""", unsafe_allow_html=True)

st.title("🤖 AI Chatbot")
st.caption("Switchable OpenAI & Ollama backends — built with Streamlit")

# ── Sidebar – configuration ───────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Configuration")

    backend = st.radio(
        "Select Backend",
        ["OpenAI", "Ollama"],
        index=0,
    )

    st.divider()

    if backend == "OpenAI":
        st.subheader("🔑 OpenAI Settings")
        openai_api_key = st.text_input(
            "API Key",
            type="password",
            placeholder="sk-...",
            help="Get your key at https://platform.openai.com/api-keys",
        )
        openai_model = st.selectbox(
            "Model",
            ["gpt-4o", "gpt-4o-mini", "gpt-4-turbo", "gpt-3.5-turbo"],
            index=1,
        )

    else:  # Ollama
        st.subheader("🦙 Ollama Settings")
        ollama_url = st.text_input(
            "Ollama Base URL",
            value="http://localhost:11434",
            help="Default Ollama address. Change if running on a different host.",
        )
        ollama_model = st.text_input(
            "Model Name",
            value="llama3",
            placeholder="llama3, mistral, phi3 …",
            help="Run `ollama list` in your terminal to see installed models.",
        )

    st.divider()
    st.subheader("🎛️ Generation Settings")
    temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1,
                            help="Higher = more creative, Lower = more focused")
    max_tokens = st.slider("Max Tokens", 128, 4096, 1024, 128)
    system_prompt = st.text_area(
        "System Prompt (optional)",
        placeholder="You are a helpful assistant…",
        help="Sets the persona/behaviour of the AI",
    )

    st.divider()
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.markdown(
        "<small>Made with ❤️ using Streamlit</small>",
        unsafe_allow_html=True,
    )

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Display chat history ──────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Helper: build messages with optional system prompt ────────────────────────
def build_messages(history, system_prompt):
    msgs = []
    if system_prompt and system_prompt.strip():
        msgs.append({"role": "system", "content": system_prompt.strip()})
    msgs.extend(history)
    return msgs

# ── Helper: call OpenAI ───────────────────────────────────────────────────────
def call_openai(messages, api_key, model, temperature, max_tokens):
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        stream=True,
    )
    for chunk in response:
        delta = chunk.choices[0].delta
        if delta.content:
            yield delta.content

# ── Helper: call Ollama ───────────────────────────────────────────────────────
def call_ollama(messages, base_url, model, temperature, max_tokens):
    url = f"{base_url.rstrip('/')}/api/chat"
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens,
        },
    }
    with requests.post(url, json=payload, stream=True, timeout=120) as resp:
        resp.raise_for_status()
        for line in resp.iter_lines():
            if line:
                data = json.loads(line)
                content = data.get("message", {}).get("content", "")
                if content:
                    yield content
                if data.get("done"):
                    break

# ── Chat input & response ─────────────────────────────────────────────────────
if prompt := st.chat_input("Type your message…"):

    # Validate config
    if backend == "OpenAI" and not openai_api_key:
        st.warning("⚠️ Please enter your OpenAI API key in the sidebar.")
        st.stop()

    if backend == "Ollama" and not ollama_model.strip():
        st.warning("⚠️ Please enter an Ollama model name in the sidebar.")
        st.stop()

    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Build API messages list
    api_messages = build_messages(
        [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
        system_prompt if backend == "OpenAI" else system_prompt,
    )

    # Stream assistant response
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""

        try:
            if backend == "OpenAI":
                stream = call_openai(
                    api_messages, openai_api_key, openai_model,
                    temperature, max_tokens,
                )
            else:
                stream = call_ollama(
                    api_messages, ollama_url, ollama_model,
                    temperature, max_tokens,
                )

            for chunk in stream:
                full_response += chunk
                placeholder.markdown(full_response + "▌")

            placeholder.markdown(full_response)

        except requests.exceptions.ConnectionError:
            full_response = "❌ **Connection Error:** Could not reach Ollama. Make sure `ollama serve` is running."
            placeholder.markdown(full_response)
        except Exception as e:
            full_response = f"❌ **Error:** {e}"
            placeholder.markdown(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})
