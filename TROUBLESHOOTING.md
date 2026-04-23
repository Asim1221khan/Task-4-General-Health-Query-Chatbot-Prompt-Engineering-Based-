# 🔧 Troubleshooting Guide — HealthBot AI

This guide covers common issues and their solutions.

---

## 🚫 Common Errors & Solutions

### 1. "No module named 'streamlit'" or Import Errors

**Error:**
```
ModuleNotFoundError: No module named 'streamlit'
```

**Solution:**
```bash
# Ensure you're in the virtual environment
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

---

### 2. "OpenAI API error: Incorrect API key provided"

**Error:**
```
RuntimeError: OpenAI API error: Incorrect API key provided
```

**Causes & Solutions:**

| Cause | Solution |
|---|---|
| No API key in `.env` | Create `.env` from `.env.example` and add your key |
| Invalid key format | OpenAI keys start with `sk-` — verify yours does |
| Expired/revoked key | Generate a new key at https://platform.openai.com/api-keys |
| `.env` not loaded | Ensure `.env` is in the project root (same folder as `app.py`) |

**Verification:**
```bash
# Print your .env file (without exposing full key)
cat .env | grep OPENAI_API_KEY | head -c 30
# Should output: OPENAI_API_KEY=sk-...
```

---

### 3. "HuggingFace API timed out"

**Error:**
```
RuntimeError: HuggingFace API timed out. The model may be loading.
```

**Cause:**  
HuggingFace free tier models have "cold start" delays (20–60 seconds) when inactive.

**Solution:**
```bash
# 1. Wait 30-60 seconds and try again
# 2. OR use OpenAI instead (faster, but requires credits):
#    Edit .env → set LLM_PROVIDER=openai
# 3. OR use a different HF model:
#    Edit config/settings.py → change HF_MODEL_ID
```

---

### 4. Port Already in Use

**Error:**
```
OSError: [Errno 48] Address already in use
```

**Solution:**
```bash
# Option A: Use a different port
streamlit run app.py --server.port 8080

# Option B: Kill the process using port 8501
# macOS/Linux:
lsof -ti:8501 | xargs kill -9

# Windows:
netstat -ano | findstr :8501
# Note the PID, then:
taskkill /PID <PID> /F
```

---

### 5. CSS Not Loading / Ugly UI

**Symptoms:**
- App shows plain Streamlit default styling
- No gradient header, no chat bubbles

**Cause:**  
`ui/styles.css` not found or not loaded.

**Solution:**
```bash
# Verify file exists
ls ui/styles.css

# If missing, re-extract the project ZIP

# If present, check app.py calls load_css():
grep "load_css()" app.py
# Should output: load_css()
```

---

### 6. Empty Responses from LLM

**Symptoms:**
- Bot sends empty bubbles or just disclaimers

**Causes & Solutions:**

| Cause | Solution |
|---|---|
| API returned empty text | Check your API status dashboard for errors |
| Safety filter triggered incorrectly | Disable temporarily in `config/settings.py` → `ENABLE_SAFETY_FILTER = False` |
| Token limit too low | Increase `OPENAI_MAX_TOKENS` in `config/settings.py` (try 800) |
| Prompt too long | Reduce `MAX_CHAT_HISTORY` in `config/settings.py` |

---

### 7. "Rate limit exceeded"

**Error:**
```
Error code: 429 - Rate limit exceeded
```

**Solution:**

**For OpenAI:**
- You've exceeded your API quota
- Check usage at https://platform.openai.com/usage
- Add credits or wait for quota reset

**For HuggingFace:**
- Free tier has rate limits (~100 requests/hour)
- Wait 1 hour or upgrade to Pro

---

### 8. Chat History Not Persisting

**Symptoms:**
- Clicking "Clear Conversation" doesn't work
- Messages disappear on refresh

**Cause:**  
Streamlit session state resets on app reload/rerun.

**Expected Behaviour:**  
Session state is **per-browser-tab** and **temporary**. Refreshing the page clears history.

**Note:**  
This is intentional — no persistent storage for privacy/safety.

---

### 9. Slow First Response

**Symptoms:**
- First message takes 10–30 seconds
- Subsequent messages are faster

**Cause:**  
Cold start for:
- OpenAI API initial connection handshake
- HuggingFace model loading from sleep state

**Solution:**  
This is normal. Wait for the first response — subsequent queries will be faster.

---

## 🧪 Testing Connectivity

### Quick API Test

Run the test script:
```bash
python test_chatbot.py
```

This tests:
- ✅ Safety filter logic
- ✅ Off-topic detection
- ✅ Input sanitisation
- ✅ LLM API connectivity

---

### Manual API Test (OpenAI)

```bash
# Test OpenAI directly (requires curl)
curl https://api.openai.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "model": "gpt-3.5-turbo",
    "messages": [{"role": "user", "content": "Hello"}],
    "max_tokens": 50
  }'
```

**Expected:** JSON response with `"choices"` array.

---

### Manual API Test (HuggingFace)

```bash
curl https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2 \
  -H "Authorization: Bearer $HF_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"inputs": "Hello, how are you?"}'
```

**Expected:** JSON response with `"generated_text"` field.

---

## 🐛 Debugging Mode

### Enable Verbose Logging

Edit `utils/helpers.py`:

```python
logger.setLevel(logging.DEBUG)  # Change from INFO to DEBUG
```

Then run:
```bash
streamlit run app.py 2>&1 | tee debug.log
```

This saves all logs to `debug.log` for inspection.

---

### Check Session State

Add to `app.py` (temporarily, before `st.set_page_config`):

```python
st.write("DEBUG — Session State:", st.session_state)
```

This displays the full session state in the sidebar.

---

## 📦 Reinstalling Dependencies

If packages are corrupted:

```bash
# Remove virtual environment
rm -rf venv

# Create fresh venv
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Reinstall
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🌐 Network Issues

### Proxy / Corporate Firewall

If behind a corporate proxy:

```bash
# Set proxy environment variables
export HTTP_PROXY=http://proxy.company.com:8080
export HTTPS_PROXY=http://proxy.company.com:8080

# Then run app
streamlit run app.py
```

### SSL Certificate Errors

```bash
# Disable SSL verification (NOT recommended for production)
export CURL_CA_BUNDLE=""
export REQUESTS_CA_BUNDLE=""
```

---

## 🔐 API Key Best Practices

### ✅ DO:
- Store keys in `.env` file
- Add `.env` to `.gitignore`
- Use environment variables in production
- Rotate keys regularly
- Use separate keys for dev/prod

### ❌ DON'T:
- Hardcode keys in Python files
- Commit `.env` to Git
- Share keys via email/chat
- Use production keys in public demos
- Reuse keys across projects

---

## 📞 Still Stuck?

1. **Check the logs** — Look for red error messages in terminal
2. **Run test script** — `python test_chatbot.py`
3. **Verify file structure** — All folders/files present?
4. **Check Python version** — Must be 3.8+
5. **Try a fresh virtual environment** — See "Reinstalling Dependencies"

---

## 🆘 Emergency Reset

Nuclear option — start completely fresh:

```bash
# 1. Delete everything
cd ..
rm -rf health_chatbot

# 2. Re-extract ZIP
unzip health_chatbot.zip
cd health_chatbot

# 3. Fresh venv
python -m venv venv
source venv/bin/activate

# 4. Install
pip install -r requirements.txt

# 5. Set up .env
cp .env.example .env
nano .env  # add your API key

# 6. Run
streamlit run app.py
```

---

**Last updated:** April 2026
