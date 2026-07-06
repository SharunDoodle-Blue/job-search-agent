# Deploy to Production (Free) — ~15 minutes

You need: a GitHub account, a free Render account, a free Vercel account, a free Groq account.

---

## Step 1 — Push to GitHub (2 min)

```bash
cd ai-job-search-agent
git init
git add .
git commit -m "Initial commit"

# Create a repo at github.com/new, then:
git remote add origin https://github.com/YOUR_USERNAME/ai-job-search-agent.git
git push -u origin main
```

---

## Step 2 — Deploy Backend + DB on Render (8 min)

1. Go to **dashboard.render.com** → New → **Blueprint**
2. Connect your GitHub repo
3. Render auto-detects `render.yaml` and creates:
   - A free **PostgreSQL** database
   - A free **Python web service** (FastAPI)
4. Under the backend service → **Environment** tab, add two vars:
   - `GROQ_API_KEY` → get free key at **console.groq.com**
   - `ALLOWED_ORIGINS` → leave blank for now (fill after Step 3)
5. Click **Deploy** — wait ~3 min for the build
6. Copy your backend URL, e.g. `https://ai-job-agent-backend.onrender.com`

---

## Step 3 — Deploy Frontend on Vercel (5 min)

1. Go to **vercel.com/new** → Import your GitHub repo
2. Framework is auto-detected as **Next.js**
3. Under **Environment Variables**, add:
   - `NEXT_PUBLIC_API_URL` = your Render URL from Step 2
     (e.g. `https://ai-job-agent-backend.onrender.com`)
4. Click **Deploy** — wait ~2 min
5. Copy your Vercel URL, e.g. `https://ai-job-search-agent.vercel.app`

---

## Step 4 — Connect them (1 min)

Back in **Render** → Backend service → Environment:
- Set `ALLOWED_ORIGINS` = your Vercel URL (e.g. `https://ai-job-search-agent.vercel.app`)
- Click **Save Changes** → Render auto-redeploys

---

## Done ✅

| Service | URL |
|---|---|
| Frontend | `https://your-app.vercel.app` |
| Backend API | `https://ai-job-agent-backend.onrender.com` |
| API Docs | `https://ai-job-agent-backend.onrender.com/docs` |

---

## Free Tier Limits

| Platform | Limit | Impact |
|---|---|---|
| Render (backend) | Spins down after 15 min inactivity | First request after idle takes ~30s to wake up |
| Render (PostgreSQL) | 90 days, then expires | Upgrade to $7/mo or migrate to Supabase for persistence |
| Vercel (frontend) | 100GB bandwidth/mo | Fine for personal/demo use |
| Groq | 14,400 req/day free | Plenty for personal use |

### Avoid Render's 90-day DB expiry for free
Use **Supabase** instead (free forever, 500MB):
1. Go to **supabase.com** → New project
2. Copy the **connection string** from Settings → Database
3. In Render, replace `DATABASE_URL` with the Supabase connection string
4. Render will create all tables automatically on first boot (SQLAlchemy does this)

