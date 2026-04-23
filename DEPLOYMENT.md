# 🚀 Deployment Guide — HealthBot AI

This guide covers deploying HealthBot AI to production environments.

⚠️ **Important:** This is a health information tool — ensure compliance with relevant regulations (HIPAA, GDPR, etc.) before public deployment.

---

## 📋 Pre-Deployment Checklist

- [ ] API keys secured in environment variables (not in code)
- [ ] `.env` file in `.gitignore`
- [ ] Safety filters enabled (`ENABLE_SAFETY_FILTER = True`)
- [ ] All disclaimers present and visible
- [ ] HTTPS/SSL configured
- [ ] Rate limiting implemented
- [ ] Logging/monitoring set up
- [ ] Legal review completed
- [ ] Terms of service / privacy policy ready

---

## 🌐 Deployment Options

### Option 1: Streamlit Community Cloud (Easiest)

**Pros:** Free, zero config, auto-SSL  
**Cons:** Resource limits, public repos only

**Steps:**

1. **Push to GitHub:**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/health_chatbot.git
git push -u origin main
```

2. **Deploy:**
- Go to https://share.streamlit.io
- Click "New app"
- Select your repository
- Set `Main file path` to `app.py`
- Add secrets (API keys) via Streamlit Cloud UI

3. **Add Secrets:**
In Streamlit Cloud dashboard → App Settings → Secrets:
```toml
OPENAI_API_KEY = "sk-your-key-here"
LLM_PROVIDER = "openai"
```

**Done!** Your app is live at `https://your-app.streamlit.app`

---

### Option 2: Docker Container

**Pros:** Portable, consistent environments  
**Cons:** Requires Docker knowledge

**Create `Dockerfile`:**

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run app
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

**Build and run:**

```bash
# Build image
docker build -t health-chatbot .

# Run container
docker run -p 8501:8501 \
  -e OPENAI_API_KEY="sk-your-key" \
  -e LLM_PROVIDER="openai" \
  health-chatbot
```

**Docker Compose (`docker-compose.yml`):**

```yaml
version: '3.8'

services:
  healthbot:
    build: .
    ports:
      - "8501:8501"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - LLM_PROVIDER=openai
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8501/_stcore/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

**Run:**
```bash
docker-compose up -d
```

---

### Option 3: AWS EC2 / DigitalOcean Droplet

**Pros:** Full control, scalable  
**Cons:** Manual setup, costs

**Steps:**

1. **Provision server** (Ubuntu 22.04 recommended)

2. **SSH into server:**
```bash
ssh ubuntu@your-server-ip
```

3. **Install dependencies:**
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.11
sudo apt install python3.11 python3.11-venv python3-pip -y

# Install nginx (reverse proxy)
sudo apt install nginx -y
```

4. **Deploy app:**
```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/health_chatbot.git
cd health_chatbot

# Set up venv
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env
nano .env
# Add your API keys
```

5. **Run with systemd (persistent service):**

Create `/etc/systemd/system/healthbot.service`:

```ini
[Unit]
Description=HealthBot AI Streamlit Application
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/health_chatbot
Environment="PATH=/home/ubuntu/health_chatbot/venv/bin"
ExecStart=/home/ubuntu/health_chatbot/venv/bin/streamlit run app.py --server.port 8501 --server.address 127.0.0.1
Restart=always

[Install]
WantedBy=multi-user.target
```

**Enable and start:**
```bash
sudo systemctl enable healthbot
sudo systemctl start healthbot
sudo systemctl status healthbot
```

6. **Configure nginx (reverse proxy + SSL):**

Create `/etc/nginx/sites-available/healthbot`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

**Enable site:**
```bash
sudo ln -s /etc/nginx/sites-available/healthbot /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

7. **Add SSL with Let's Encrypt:**
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

**Done!** App is live at `https://your-domain.com`

---

### Option 4: Google Cloud Run (Serverless)

**Pros:** Auto-scaling, pay-per-use  
**Cons:** Requires GCP account

**Create `Dockerfile`** (same as Option 2)

**Deploy:**

```bash
# Build and push to GCP
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/health-chatbot

# Deploy to Cloud Run
gcloud run deploy health-chatbot \
  --image gcr.io/YOUR_PROJECT_ID/health-chatbot \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars OPENAI_API_KEY="sk-your-key",LLM_PROVIDER="openai"
```

---

## 🔐 Security Best Practices

### 1. Environment Variables

**Never** hardcode API keys. Use:

- **Local:** `.env` file
- **Docker:** `-e` flags or env_file
- **Cloud:** Secret managers (AWS Secrets Manager, GCP Secret Manager)
- **Streamlit Cloud:** Secrets UI

### 2. HTTPS/SSL

Always use HTTPS in production:
- **Streamlit Cloud:** Automatic
- **Custom domain:** Use Let's Encrypt (free)
- **Load balancer:** Configure SSL termination

### 3. Rate Limiting

Prevent abuse by limiting requests:

**Add to `app.py` (before LLM call):**

```python
import time

# Simple rate limiter (per session)
if "last_request_time" not in st.session_state:
    st.session_state["last_request_time"] = 0

current_time = time.time()
if current_time - st.session_state["last_request_time"] < 3:
    st.error("⏱️ Please wait 3 seconds between messages")
    st.stop()

st.session_state["last_request_time"] = current_time
```

**For production, use:**
- Redis-based rate limiting
- API gateway rate limits (AWS API Gateway, GCP Cloud Endpoints)
- CDN rate limiting (Cloudflare)

### 4. Input Validation

Already implemented in `utils/helpers.py`:
- XSS prevention (HTML tag stripping)
- Length limits (500 chars)
- Whitespace normalisation

### 5. Logging & Monitoring

**Add structured logging:**

```python
# In app.py
import logging
import json

# Configure JSON logging
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter(
    '{"time":"%(asctime)s", "level":"%(levelname)s", "msg":"%(message)s"}'
))
logger = logging.getLogger("healthbot")
logger.addHandler(handler)

# Log all queries (anonymised)
logger.info(f"Query received: {sanitise_input(user_input)[:50]}")
```

**Monitoring tools:**
- **Streamlit Cloud:** Built-in analytics
- **Self-hosted:** Prometheus + Grafana
- **Cloud:** CloudWatch (AWS), Cloud Logging (GCP)

---

## 📊 Performance Optimisation

### 1. Caching

Add to `app.py`:

```python
from functools import lru_cache

@st.cache_data(ttl=3600)  # Cache for 1 hour
def get_cached_llm_response(query_hash):
    # ... LLM call
    pass
```

### 2. Connection Pooling

For high traffic, use connection pools:

```python
# In llm_handler.py
from openai import OpenAI

# Reuse client instance
_client = None

def get_openai_client():
    global _client
    if _client is None:
        _client = OpenAI(api_key=OPENAI_API_KEY)
    return _client
```

### 3. CDN for Static Assets

Serve `ui/styles.css` from CDN for faster loading.

---

## 📈 Scaling Strategies

| Traffic Level | Strategy |
|---|---|
| < 100 users/day | Single EC2 instance or Streamlit Cloud |
| 100–1000 users/day | Docker + Load balancer + 2–3 instances |
| 1000+ users/day | Kubernetes cluster + auto-scaling |
| 10,000+ users/day | API Gateway + Lambda functions + DynamoDB |

---

## 🏥 Compliance Considerations

### HIPAA (US Healthcare)

If handling Protected Health Information (PHI):
- ❌ **This app is NOT HIPAA-compliant** out of the box
- Requires: BAA with OpenAI, encrypted storage, audit logs
- Recommendation: Do NOT collect/store user health data

### GDPR (EU)

If serving EU users:
- Add cookie consent banner
- Privacy policy (data usage, retention)
- Right to deletion (clear session state)
- Data processing agreement with LLM provider

### General Legal

**Required:**
- Terms of Service
- Privacy Policy
- Medical Disclaimer (already included)
- Age verification (13+ or 18+)

**Recommended:**
- Professional liability insurance
- Legal review before launch
- Consult healthcare legal expert

---

## 🧪 Production Testing

Before going live:

```bash
# 1. Run test suite
python test_chatbot.py

# 2. Load testing (requires locust)
pip install locust
locust -f load_test.py --host http://localhost:8501

# 3. Security scan (requires safety)
pip install safety
safety check

# 4. Dependency audit
pip-audit
```

---

## 📱 Mobile Optimisation

Already included:
- Responsive CSS (works on mobile)
- Touch-friendly buttons

**Enhancements:**
- Add viewport meta tag (Streamlit handles this)
- Test on iOS Safari, Android Chrome
- Consider PWA manifest for "Add to Home Screen"

---

## 🔄 CI/CD Pipeline

**Example GitHub Actions (`.github/workflows/deploy.yml`):**

```yaml
name: Deploy HealthBot

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: pip install -r requirements.txt
      
      - name: Run tests
        run: python test_chatbot.py
      
      - name: Deploy to Streamlit Cloud
        run: |
          # Streamlit Cloud auto-deploys on git push
          echo "Deployment triggered"
```

---

## 📞 Support & Maintenance

**Recommended schedule:**

| Task | Frequency |
|---|---|
| Check error logs | Daily |
| Review safety filter hits | Weekly |
| Update dependencies | Monthly |
| Rotate API keys | Quarterly |
| Legal/compliance review | Annually |

---

**Last updated:** April 2026
