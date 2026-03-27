# 🔍 Smart Research Assistant

> A provider-agnostic AI research agent that takes any topic and
> generates a detailed research report — right in your terminal.

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat&logo=python)
![OpenAI Agents SDK](https://img.shields.io/badge/OpenAI%20Agents%20SDK-latest-green?style=flat)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat)

---

## 📺 Demo

<img src="assets/demo.gif" width="700" alt="Smart Research Assistant Demo"/>

---

## ✨ Features

- 🔌 **Provider agnostic** — works with any OpenAI-compatible provider
  (Groq, Gemini, OpenRouter, Ollama, etc.)
- 🧠 **Single agent architecture** — LLM researches and writes report itself
- ⚡ **Fast** — runs entirely in terminal, no UI overhead
- 🆓 **Free tier friendly** — tested with Groq free tier

---

## 🏗 Architecture
```
User enters topic
      ↓
Smart Research Agent
(LLM decides how to research and structure report)
      ↓
Final Report printed in terminal
```

---

## 🚀 Setup

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/smart-research-assistant.git
cd smart-research-assistant
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure your provider
```bash
cp .env.example .env
```

Edit `.env` with your provider details:
```bash
# Groq (free) — https://console.groq.com
BASE_URL=https://api.groq.com/openai/v1
API_KEY=gsk_xxxxxxxxxxxx
MODEL=llama-3.3-70b-versatile

# OR Gemini (free) — https://aistudio.google.com
# BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
# API_KEY=AIzaxxxxxxxxxxxx
# MODEL=gemini-2.5-flash

# OR OpenRouter (free models) — https://openrouter.ai
# BASE_URL=https://openrouter.ai/api/v1
# API_KEY=sk-or-v1-xxxxxxxxxxxx
# MODEL=meta-llama/llama-3.3-70b-instruct:free
```

### 4. Run
```bash
python main.py
```

---

## 🔌 Supported Providers

| Provider | Base URL | Free Tier |
|---|---|---|
| Groq | `https://api.groq.com/openai/v1` | ✅ |
| Gemini | `https://generativelanguage.googleapis.com/v1beta/openai/` | ✅ |
| OpenRouter | `https://openrouter.ai/api/v1` | ✅ |
| Ollama | `http://localhost:11434/v1` | ✅ local |
| OpenAI | `https://api.openai.com/v1` | ❌ |

---

## 🛠 Tech Stack

- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python)
- [Python 3.11+](https://python.org)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

---

## 📁 Project Structure
```
smart-research-assistant/
├── main.py          # entry point, user input,agent defintio
├── .env.example     # provider config template
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🧑‍💻 What I Learned

- OpenAI Agents SDK core primitives (Agent, Runner)
- Provider-agnostic setup via `OpenAIChatCompletionsModel`
- Async Python patterns
- Clean project structure for AI agents

---

## 📄 License

MIT — free to use and modify.