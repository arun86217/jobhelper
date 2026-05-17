# AI Resume Intelligence Platform

An AI-powered Resume Intelligence and Interview Preparation platform built using:

- FastAPI
- Streamlit
- OpenAI-Compatible APIs
- Async Streaming Responses

This platform helps candidates:

- Analyze resume vs job description compatibility
- Generate recruiter-style ATS evaluations
- Rewrite resumes professionally
- Prepare for technical interviews
- Generate HR + behavioral answers
- Export outputs as PDF/TXT
- Use any LLM provider (Bring Your Own API Key)

--------------------------------------------------

# FEATURES

## Resume Match Analysis

AI-powered recruiter-style analysis including:

- ATS Match Score
- Technical Match Score
- Experience Match Score
- Domain Match Score
- Hiring Recommendation
- Recruiter Impression
- Resume Strengths
- Resume Weaknesses
- Missing Skills
- Missing Keywords
- Interview Probability
- Improvement Recommendations

--------------------------------------------------

## Resume Rewriting

Generate ATS-optimized resumes with:

- Professional Summary
- Skills
- Experience
- Projects
- Education
- Certifications
- Better formatting
- Better readability
- Better keyword alignment

--------------------------------------------------

## Interview Preparation

Generate:

- HR Questions
- Technical Questions
- Behavioral Questions
- STAR Answers
- Resume-Based Questions
- Project Deep Dive Questions
- System Design Discussions
- Technical Explanations
- Recruiter Expectations
- Interview Tips

--------------------------------------------------

# SUPPORTED PROVIDERS

Works with:

- OpenAI
- Groq
- OpenRouter
- TogetherAI
- Ollama
- Any OpenAI-Compatible API

--------------------------------------------------

# PROJECT STRUCTURE

```
jobhelper/

backend/
- api/
- config/
- prompts/
- schemas/
- services/
- utils/
- main.py

frontend/
- utils/
- app.py

requirements.txt
README.md
```

--------------------------------------------------

# INSTALLATION

## 1. Clone Repository

```bash
git clone YOUR_GITHUB_URL
```

```bash
cd jobhelper
```

--------------------------------------------------

## 2. Create Virtual Environment

Windows:

```bash
python -m venv venv
```

Activate:

```bash
venv\\Scripts\\activate
```

--------------------------------------------------

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

--------------------------------------------------

# RUNNING THE APPLICATION

## Start Backend

```bash
uvicorn backend.main:app --reload
```

Backend runs on:

```
http://localhost:8000
```

--------------------------------------------------

## Start Frontend

Open another terminal.

```bash
streamlit run frontend/app.py
```

Frontend runs on:

```
http://localhost:8501
```

--------------------------------------------------

# ONE-CLICK LAUNCHER

You can also use (needs folder path adjustments ):

```
launch_jobhelper.bat
```

This automatically:

- activates virtual environment
- starts backend
- starts frontend
- opens browser

--------------------------------------------------

# LLM CONFIGURATION

The application supports Bring Your Own Model/API Key.

Supported examples:

| Provider | Base URL |
|---|---|
| OpenAI | https://api.openai.com/v1 |
| Groq | https://api.groq.com/openai/v1 |
| OpenRouter | https://openrouter.ai/api/v1 |
| TogetherAI | https://api.together.xyz/v1 |
| Ollama | http://localhost:11434/v1 |

--------------------------------------------------

# EXPORT FEATURES

Generated outputs can be:

- Downloaded as TXT
- Downloaded as PDF
- Copied directly

--------------------------------------------------

# STREAMING RESPONSES

The platform supports real-time streaming responses for:

- Resume analysis
- Resume rewriting
- Interview preparation

--------------------------------------------------

# ENVIRONMENT VARIABLES

Optional .env:

```env
API_TIMEOUT=300
MAX_UPLOAD_SIZE_MB=10
LOG_LEVEL=INFO
DEFAULT_MODEL=gpt-4o-mini
```

--------------------------------------------------

# FUTURE IMPROVEMENTS

Planned features:

- Resume upload (PDF/DOCX)
- Multi-agent evaluation
- Cover letter generation
- Job scraping
- Vector search memory
- Interview voice mode
- AI mock interviews
- RAG-based company preparation

--------------------------------------------------

# LICENSE

MIT License

--------------------------------------------------

# AUTHOR

Built while actively job hunting and preparing for interviews.

Hope this helps others too 🚀