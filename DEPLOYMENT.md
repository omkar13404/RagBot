# 🚀 RAG Chatbot Deployment Guide

## Option 1: Streamlit Cloud (Easiest - FREE) ⭐

### Prerequisites
- GitHub account
- Streamlit Cloud account (free)

### Steps

#### 1. Push to GitHub
```bash
cd o:\rag chatbot
git init
git add .
git commit -m "Initial RAG chatbot setup"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/rag-chatbot.git
git push -u origin main
```

#### 2. Create Secrets File
Create `.streamlit/secrets.toml` in your project:
```toml
GOOGLE_API_KEY = "your-api-key-here"
# OR
OPENAI_API_KEY = "your-api-key-here"
MODEL_PROVIDER = "google"
LLM_MODEL = "gemini-2.5-flash"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
```

**DO NOT commit this file!** (Add to .gitignore)

#### 3. Deploy on Streamlit Cloud
1. Go to: https://streamlit.io/cloud
2. Click "New app"
3. Select your GitHub repository
4. Select branch: `main`
5. Select file: `app.py`
6. Click "Deploy"
7. Add secrets in Settings → Secrets

**✅ Your app will be live in 1-2 minutes!**

**Share URL:** `https://your-username-rag-chatbot.streamlit.app`

---

## Option 2: Docker + Render/Railway (FREE with limits)

### Prerequisites
- Docker installed
- Render or Railway account

### Steps

#### 1. Create Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

#### 2. Create .dockerignore
```
__pycache__
*.pyc
.env
.git
.gitignore
.streamlit/secrets.toml
data/vector_store
```

#### 3. Deploy to Render
1. Create account: https://render.com
2. Click "New +" → "Web Service"
3. Connect GitHub repository
4. Fill in details:
   - **Name:** rag-chatbot
   - **Runtime:** Docker
   - **Port:** 8501
5. Add environment variables:
   - GOOGLE_API_KEY=your-key
   - MODEL_PROVIDER=google
6. Click "Create Web Service"

**Cost:** Free tier has limits, paid plans start at $7/month

---

## Option 3: Docker + AWS EC2 (Pay-as-you-go)

### Prerequisites
- AWS account
- Docker installed locally

### Steps

#### 1. Build Docker Image
```bash
docker build -t rag-chatbot .
```

#### 2. Launch EC2 Instance
1. Go to AWS Console → EC2
2. Launch instance:
   - **AMI:** Ubuntu 22.04 LTS
   - **Instance type:** t3.micro (free tier) or t3.small
   - **Storage:** 20GB
3. Security group: Allow ports 8501, 80, 443

#### 3. SSH & Deploy
```bash
ssh -i your-key.pem ubuntu@your-ec2-ip

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Clone your repo
git clone https://github.com/YOUR_USERNAME/rag-chatbot.git
cd rag-chatbot

# Create .env file with your secrets
nano .env
# Add: GOOGLE_API_KEY=your-key, MODEL_PROVIDER=google, etc.

# Run Docker
docker build -t rag-chatbot .
docker run -p 8501:8501 \
  -e GOOGLE_API_KEY=$GOOGLE_API_KEY \
  -e MODEL_PROVIDER=google \
  rag-chatbot
```

**Access:** `http://your-ec2-ip:8501`

---

## Option 4: Docker + Heroku (Deprecated - Use Render Instead)

Heroku free tier ended. Use **Render** instead (Option 2).

---

## Option 5: Docker + DigitalOcean App Platform

### Steps
1. Create DigitalOcean account
2. Create app from GitHub
3. Add Dockerfile
4. Set environment variables
5. Deploy

**Cost:** Starts at $5/month

---

## Recommended Deployment Path

### For Quick Testing (FREE)
```
Streamlit Cloud ← EASIEST & FREE ⭐
```

### For Production (LOW COST)
```
Docker + Render ($7/month) ← RECOMMENDED
```

### For Scale/Custom
```
Docker + AWS ECS ($50+/month)
```

---

## Security Best Practices for Deployment

### 1. Environment Variables
**NEVER commit `.env` file!**

```bash
# .gitignore should include:
.env
.env.local
.streamlit/secrets.toml
data/vector_store/*.faiss
```

### 2. Use Secrets Management
- Streamlit Cloud: Settings → Secrets
- Render: Environment variables
- AWS: Secrets Manager
- DigitalOcean: App spec environment

### 3. API Key Rotation
- Rotate keys monthly
- Use separate keys for dev/prod
- Monitor usage in provider dashboard

### 4. HTTPS Only
- Streamlit Cloud: Automatic ✅
- Docker: Use reverse proxy (nginx)
- AWS: Use ALB + ACM certificate

### 5. Rate Limiting
- Set API quota limits in provider dashboard
- Add request throttling in code:

```python
import time
from functools import wraps

def rate_limit(calls_per_minute=10):
    def decorator(func):
        last_called = [0]
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            wait_time = 60.0 / calls_per_minute - elapsed
            if wait_time > 0:
                time.sleep(wait_time)
            result = func(*args, **kwargs)
            last_called[0] = time.time()
            return result
        return wrapper
    return decorator
```

---

## Troubleshooting Deployment

### "ModuleNotFoundError"
```bash
# Make sure requirements.txt is in project root
pip install -r requirements.txt
```

### "API key not found"
- Check environment variables in deployment platform
- Verify key format is correct
- Ensure secrets are properly configured

### "Port already in use"
```bash
# Use different port
streamlit run app.py --server.port 8502
```

### "Out of memory"
- Use smaller embedding model
- Limit vector store size
- Use t3.small EC2 instance instead of micro

---

## Deployment Checklist

- [ ] Test app locally with real API keys
- [ ] Update requirements.txt
- [ ] Add Dockerfile (if using Docker)
- [ ] Create .gitignore with .env, secrets, cache
- [ ] Push to GitHub
- [ ] Set up environment variables in platform
- [ ] Test deployed version
- [ ] Monitor logs and usage
- [ ] Set up error alerts

---

## Cost Comparison

| Platform | Cost | Setup Time | Ease |
|----------|------|-----------|------|
| **Streamlit Cloud** | FREE | 5 min | ⭐⭐⭐⭐⭐ |
| **Render** | $7/mo | 10 min | ⭐⭐⭐⭐ |
| **DigitalOcean** | $5-12/mo | 15 min | ⭐⭐⭐ |
| **AWS EC2** | $5-20/mo | 20 min | ⭐⭐⭐ |
| **Heroku** | Deprecated | - | - |

---

## Next Steps

1. **Quick Deploy (5 min):** Use Streamlit Cloud
2. **Production Ready:** Docker + Render
3. **Advanced:** Docker + AWS with custom domain

Choose based on your needs! 🚀
