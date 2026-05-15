# 🤖 AI Chatbot — OpenAI & Ollama

A simple, clean Streamlit chatbot that lets you switch between **OpenAI** (cloud) and **Ollama** (local) backends from the sidebar.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-red)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

- 🔀 **Switchable backends** — toggle between OpenAI and Ollama in the sidebar
- 🌊 **Streaming responses** — tokens appear in real time as the model generates
- 🧠 **Custom system prompt** — set the AI's persona or instructions
- 🎛️ **Tunable controls** — temperature and max tokens sliders
- 🗑️ **Clear chat** — reset conversation with one click
- 🔒 **Secret-safe** — API key entered in UI, never stored in code

---

## 📁 Project Structure

```
ai-chatbot/
├── app.py               # Main Streamlit application
├── requirements.txt     # Python dependencies
├── .env.example         # Template for environment variables
├── .gitignore           # Keeps secrets and junk out of git
└── README.md            # This file
```

---

## 🚀 Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/ai-chatbot.git
cd ai-chatbot
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

The app opens at **http://localhost:8501** in your browser.

---

## 🔑 OpenAI Setup

1. Get your API key from [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. In the sidebar, select **OpenAI**, paste your key, and pick a model
3. Start chatting!

> Your API key is entered directly in the UI and is never written to disk.

---

## 🦙 Ollama Setup

Ollama lets you run LLMs **100% locally** for free.

### Install Ollama

| Platform | Command |
|----------|---------|
| macOS    | `brew install ollama` |
| Linux    | `curl -fsSL https://ollama.com/install.sh \| sh` |
| Windows  | Download from [ollama.com](https://ollama.com) |

### Pull a model & start the server

```bash
ollama pull llama3        # download the model (~4 GB)
ollama serve              # start the local API server
```

### Connect in the app

1. Select **Ollama** in the sidebar
2. Base URL: `http://localhost:11434` (default)
3. Model name: `llama3` (or whatever you pulled)
4. Start chatting!

Popular free models to try:

| Model | Size | Best for |
|-------|------|----------|
| `llama3` | 4 GB | General chat |
| `mistral` | 4 GB | Instruction following |
| `phi3` | 2 GB | Fast, lightweight |
| `codellama` | 4 GB | Coding tasks |

---

## ⚙️ Sidebar Controls

| Control | Description |
|---------|-------------|
| Backend | Switch between OpenAI and Ollama |
| API Key / URL | Credentials for the selected backend |
| Model | Which model to use |
| Temperature | Creativity (0 = focused, 2 = wild) |
| Max Tokens | Maximum response length |
| System Prompt | Sets the AI's persona or task |
| Clear Chat | Wipes the conversation history |

---

## 🔒 Security Notes

- **Never commit** your `.env` file or API keys — `.gitignore` blocks `.env` automatically
- For production deployment, use [Streamlit Secrets](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management) instead of pasting keys in the UI

---

## 📦 Deploying to Streamlit Community Cloud

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io) and connect your repo
3. Add your `OPENAI_API_KEY` under **Settings → Secrets**:
   ```toml
   OPENAI_API_KEY = "sk-..."
   ```
4. Deploy — done!

> Note: Ollama requires a locally running server, so it won't work on Streamlit Cloud unless you expose your local Ollama via a tunnel (e.g. ngrok).

---

## 🛠️ Tech Stack

- [Streamlit](https://streamlit.io) — UI framework
- [OpenAI Python SDK](https://github.com/openai/openai-python) — OpenAI API client
- [Ollama](https://ollama.com) — Local LLM runner
- [Requests](https://requests.readthedocs.io) — HTTP client for Ollama API

---

## 📄 License

MIT — free to use, modify, and distribute.
