# AI Job Search & Apply Agent

> Enterprise-grade PWA — Next.js 15 frontend + FastAPI backend with multi-agent AI pipeline, RAG, JWT auth, and PostgreSQL.

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│  Next.js 15 Frontend (PWA)                                      │
│  ├── Auth (real JWT ↔ backend, or localStorage mock)            │
│  ├── Job Search → GET /jobs/search                              │
│  ├── AI Matching → POST /matching/analyze                       │
│  ├── Applications → POST/GET/PATCH /applications                │
│  └── Resume Upload → POST /resume/upload                        │
└────────────────────┬────────────────────────────────────────────┘
                     │ HTTP (NEXT_PUBLIC_API_URL)
┌────────────────────▼────────────────────────────────────────────┐
│  FastAPI Backend                                                 │
│  ├── /auth      — register, login, JWT /me                      │
│  ├── /resume    — upload (PDF/DOCX), parse, update              │
│  ├── /jobs      — search, filter, dynamic scoring               │
│  ├── /applications — apply, list, status updates                │
│  ├── /profile   — get/update user + skills                      │
│  ├── /analytics — dashboard stats, monthly trends               │
│  └── /matching  — multi-agent AI pipeline (Groq Llama 3 70B)   │
│       ├── ResumeAgent  → ATS score, strengths, gaps             │
│       └── MatchingAgent → match %, interview probability        │
└────────────────────┬──────────────────┬─────────────────────────┘
                     │                  │
            PostgreSQL 16          ChromaDB (RAG)
          (users, resumes,        (resume vector store
           jobs, applications)     for few-shot examples)
```

---

## Quick Start

### Option A — Full Stack (Docker Compose)

```bash
# 1. Copy and fill env
cp backend/.env.example backend/.env
# Set GROQ_API_KEY in backend/.env (optional — works without it in mock mode)

# 2. Start everything
docker compose up --build

# Frontend → http://localhost:3000
# Backend  → http://localhost:8000
# API docs → http://localhost:8000/docs
```

### Option B — Local Development

**Backend:**
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# Create a .env file from the example
cp .env.example .env
# Edit .env with your values

# Start PostgreSQL (or use Docker just for DB):
docker run -d --name pgdev -e POSTGRES_USER=user -e POSTGRES_PASSWORD=password \
  -e POSTGRES_DB=ai_job_agent -p 5432:5432 postgres:16

uvicorn app.main:app --reload --port 8000
```

**Frontend:**
```bash
# In project root
cp .env.local.example .env.local
# Set NEXT_PUBLIC_API_URL=http://localhost:8000 in .env.local

npm install
npm run dev
# → http://localhost:3000
```

### Option C — Frontend Only (Demo/Offline Mode)

```bash
npm install && npm run dev
# Leave NEXT_PUBLIC_API_URL unset — uses localStorage mock
```

---

## Environment Variables

### Backend (`backend/.env`)
| Variable | Required | Default | Description |
|---|---|---|---|
| `DATABASE_URL` | ✅ | — | PostgreSQL connection string |
| `SECRET_KEY` | ✅ | — | JWT signing key (min 32 chars) |
| `ALGORITHM` | | `HS256` | JWT algorithm |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | | `1440` | Token TTL (24h) |
| `GROQ_API_KEY` | | — | Groq API key for AI features |
| `ALLOWED_ORIGINS` | | `http://localhost:3000` | CORS origins (comma-separated) |
| `UPLOAD_DIR` | | `/tmp/uploads` | Resume file storage path |

### Frontend (`.env.local`)
| Variable | Required | Default | Description |
|---|---|---|---|
| `NEXT_PUBLIC_API_URL` | | `""` | Backend URL. Empty = demo mode |

---

## API Reference

Full docs at `http://localhost:8000/docs` (Swagger UI) when backend is running.

Key endpoints:

| Method | Path | Description |
|---|---|---|
| POST | `/auth/register` | Create account, returns JWT |
| POST | `/auth/login` | Login, returns JWT |
| GET | `/auth/me` | Current user profile |
| POST | `/resume/upload` | Upload PDF/DOCX resume |
| GET | `/resume` | Get parsed resume data |
| GET | `/jobs/search` | Search + filter jobs |
| POST | `/applications` | Apply to a job |
| GET | `/applications` | List all applications |
| PATCH | `/applications/{id}/status` | Update application status |
| POST | `/matching/analyze` | Run AI resume↔JD analysis |
| GET | `/analytics/dashboard` | Dashboard statistics |

---

## AI Features

The AI pipeline uses **Groq** (Llama 3 70B) and runs in two stages:

1. **ResumeAgent** — Parses resume, produces ATS score, strengths, weaknesses, missing skills
2. **MatchingAgent** — Takes ResumeAgent output + JD, produces match %, interview probability, salary estimate

Both agents fall back to heuristic scoring if `GROQ_API_KEY` is not set.

RAG (ChromaDB + sentence-transformers) provides few-shot examples to the LLM for better parsing quality.

---

## Production Checklist

- [ ] Set a strong `SECRET_KEY` (≥ 32 random chars)
- [ ] Set `GROQ_API_KEY` for live AI features
- [ ] Set `ALLOWED_ORIGINS` to your frontend domain only
- [ ] Use a managed PostgreSQL (RDS, Supabase, Neon, etc.)
- [ ] Mount a persistent volume for `UPLOAD_DIR`
- [ ] Set up Prometheus + Grafana (configs in `backend/monitoring/`)
- [ ] Enable HTTPS via a reverse proxy (Nginx / Caddy)
