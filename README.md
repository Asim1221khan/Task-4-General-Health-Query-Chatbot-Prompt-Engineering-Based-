# 🩺 HealthBot AI — Intelligent Health Information Chatbot

> **⚠️ Medical Disclaimer:** HealthBot AI provides general health information only.
> It does not diagnose medical conditions, prescribe medications, or replace professional
> medical advice. Always consult a licensed healthcare professional.

---

## 📋 Overview

HealthBot AI is a production-quality, AI-powered health information chatbot built with:

- **Python** — Core language
- **Streamlit** — Modern, responsive frontend
- **OpenAI GPT-3.5-turbo** — Primary LLM (with HuggingFace Mistral-7B fallback)
- **Modular Architecture** — Clean separation of concerns across dedicated modules

### Key Features

| Feature | Description |
|---|---|
| 💬 Chat Interface | Real-time chat with message history and timestamps |
| 🛡️ Safety Filter | Multi-category risky query detection with safe responses |
| 🎯 Prompt Engineering | System prompt enforcing safe, non-diagnostic behaviour |
| 🎨 Custom UI | Professional dark-blue medical-themed design with chat bubbles |
| 🔄 Dual LLM Support | OpenAI (primary) + HuggingFace Mistral-7B (fallback) |
| ⚕️ Disclaimers | Automatic medical disclaimers on all responses |

---

## 🗂️ Project Structure

```
health_chatbot/
│
├── app.py                    # ← Main Streamlit app (entry point)
│
├── chatbot/
│   ├── __init__.py           # Package exports
│   ├── llm_handler.py        # OpenAI & HuggingFace API calls
│   ├── prompt_engine.py      # System prompt & message formatting
│   └── safety_filter.py      # Risky query detection & safe responses
│
├── ui/
│   ├── __init__.py
│   ├── ui_design.py          # Streamlit UI component functions
│   └── styles.css            # Custom CSS (chat bubbles, header, sidebar)
│
├── config/
│   ├── __init__.py
│   └── settings.py           # API keys, model settings, app constants
│
├── utils/
│   ├── __init__.py
│   └── helpers.py            # Input sanitisation, logging, session helpers
│
├── .env.example              # Template for environment variables
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

---

## ⚙️ Setup Instructions

### Prerequisites

- Python **3.8 or higher**
- `pip` package manager
- An OpenAI API key **or** a HuggingFace API token

---

### Step 1 — Clone / Download the Project

```bash
# If downloaded as a ZIP, extract it:
unzip health_chatbot.zip
cd health_chatbot
```

---

### Step 2 — Create a Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

---

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Step 4 — Configure API Keys

Copy the example environment file:

```bash
cp .env.example .env
```

Open `.env` in a text editor and fill in your credentials:

```env
# Choose your LLM provider: "openai" or "huggingface"
LLM_PROVIDER=openai

# Option A: OpenAI (Recommended)
# Get key at: https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-your-key-here

# Option B: HuggingFace (Free fallback)
# Get token at: https://huggingface.co/settings/tokens
HF_API_TOKEN=hf_your-token-here
```

> 💡 **Tip:** You only need one API key. If both are set, OpenAI is used by default.

---

### Step 5 — Run the Application

```bash
streamlit run app.py
```

The app will open automatically in your browser at **http://localhost:8501**

---

## 🔑 API Key Setup Details

### OpenAI API Key

1. Go to [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Click **"Create new secret key"**
3. Copy the key (starts with `sk-`)
4. Paste into `.env` as `OPENAI_API_KEY=sk-...`

> ⚠️ OpenAI requires a paid account with credits. New accounts may receive free credits.

### HuggingFace Token (Free Fallback)

1. Go to [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. Click **"New token"** → Select **"Read"** role
3. Copy the token (starts with `hf_`)
4. Paste into `.env` as `HF_API_TOKEN=hf_...`
5. In `.env`, set `LLM_PROVIDER=huggingface`

> ⚠️ HuggingFace free tier may have cold-start delays (model loading ~30 seconds).

---

## 💡 Example Queries

Try asking HealthBot AI:

```
What causes a sore throat?
Is paracetamol safe for children?
What are the symptoms of diabetes?
How can I improve my sleep quality?
What is hypertension?
How much water should I drink daily?
Are there natural remedies for a cold?
What is a balanced diet?
How does stress affect the body?
What are the benefits of regular exercise?
```

---

## 🛡️ Safety Filter Categories

The safety filter detects and handles 5 risk categories:

| Category | Examples | Action |
|---|---|---|
| 🚨 Emergency Symptoms | "chest pain", "can't breathe" | Direct to emergency services |
| 💉 Suicide / Self-Harm | "want to die", "self-harm" | Crisis helpline resources |
| 💊 Specific Dosage | "how many mg", "how many pills" | Redirect to pharmacist |
| 🔍 Diagnosis Request | "do I have cancer", "am I diabetic" | Redirect to doctor |
| 📋 Prescription Drugs | opioids, "drug interaction" | Redirect to healthcare provider |

---

## 🎨 UI Features

- **Gradient hero header** with pulse status indicator
- **Custom chat bubbles** — blue for user, white for bot
- **Typing animation** while awaiting LLM response
- **Welcome screen** with example query chips
- **Sidebar** with quick questions, session stats, clear button
- **Responsive layout** works on desktop and mobile

---

## 🗜️ How to ZIP the Project

### macOS / Linux

```bash
# Navigate to the PARENT directory of health_chatbot/
cd ..

# Create a ZIP archive
zip -r health_chatbot.zip health_chatbot/

# The ZIP file will be created at the current location.
```

### Windows (PowerShell)

```powershell
# Navigate to parent directory
cd ..

# Create ZIP
Compress-Archive -Path health_chatbot -DestinationPath health_chatbot.zip
```

### Windows (Command Prompt with 7-Zip)

```cmd
7z a health_chatbot.zip health_chatbot\
```

---

## 🚀 Quick Reference

| Task | Command |
|---|---|
| Install dependencies | `pip install -r requirements.txt` |
| Run the app | `streamlit run app.py` |
| Run on custom port | `streamlit run app.py --server.port 8080` |
| Deactivate venv | `deactivate` |

---

## 🔧 Configuration Options

Edit `config/settings.py` to customise:

| Setting | Default | Description |
|---|---|---|
| `LLM_PROVIDER` | `"openai"` | Primary LLM provider |
| `OPENAI_MODEL` | `"gpt-3.5-turbo"` | OpenAI model name |
| `OPENAI_TEMPERATURE` | `0.4` | Response creativity (0=deterministic) |
| `ENABLE_SAFETY_FILTER` | `True` | Toggle safety filtering |
| `MAX_CHAT_HISTORY` | `20` | Max messages kept in context |
| `SHOW_TIMESTAMPS` | `True` | Show time on messages |

---

## ⚠️ Important Notes

1. **This tool is NOT a medical device** and provides information only.
2. **Always direct emergency situations** to appropriate emergency services.
3. **Never store real patient data** — this app has no persistent storage.
4. **API keys** should never be committed to version control.
5. **Production deployment** should use HTTPS and environment-variable secrets managers.

---

## 📄 License

This project is intended for educational and demonstration purposes.
All health information provided is general in nature and should not be used for medical decisions.
