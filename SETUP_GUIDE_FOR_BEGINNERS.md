# AI Job Search Agent - Complete Setup Guide (Beginner Friendly)

**இந்த Guide-ஐ படிச்சு நீங்க எளிதா project-ஐ setup பண்ணலாம்.**  
Even if you are a complete beginner, follow step by step.

---

## 1. Download and Install (Pre-requisites)

### Step 1: Install Required Tools

#### A. Git (Version Control)
```bash
# Windows
# Download from: https://git-scm.com/download/win

# Mac
brew install git

# Ubuntu/Linux
sudo apt update
sudo apt install git -y
```

#### B. Node.js (Frontend)
- Download **LTS version** from: https://nodejs.org
- Install it (default options is fine)

**Screenshot Description**: 
நீங்க https://nodejs.org-ஐ open பண்ணும்போது பெரிய பச்சை நிற "Download" button தெரியும். அதுல "LTS" என்று எழுதி இருக்கும். அதை click பண்ணி install பண்ணுங்க.

Check installation:
```bash
node --version
npm --version
```

#### C. Python (Backend)
- Download Python 3.12 from: https://www.python.org/downloads/
- **Important**: Tick "Add Python to PATH" during installation

Check:
```bash
python --version
pip --version
```

#### D. Docker (Recommended for easy run)
- Download Docker Desktop from: https://www.docker.com/products/docker-desktop
- Install and open Docker Desktop (keep it running)

**Screenshot Description**: 
Docker Desktop install பண்ணிட்டு open பண்ணும்போது whale (திமிங்கலம்) logo தெரியும். அது running ஆ இருக்கணும் (green color-ஆ இருக்கும்).

Check:
```bash
docker --version
```

#### E. PostgreSQL (Database)
- Download from: https://www.postgresql.org/download/
- During installation, remember the password you set for user `postgres`

#### F. Optional but Recommended
- **VS Code** (Code Editor): https://code.visualstudio.com/
- **Postman** (API Testing): https://www.postman.com/downloads/

---

## 2. How to Run the Project Locally (Step by Step)

### Step 1: Download the Project

```bash
# Open Terminal / Command Prompt

# Go to any folder you like
cd Desktop

# Clone the project (or download ZIP and extract)
git clone <your-repo-link>
cd ai-job-search-agent
```

### Step 2: Run Backend (FastAPI)

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the backend server
uvicorn app.main:app --reload --port 8000
```

**Screenshot Description**: 
Terminal-ஐ open பண்ணி மேலே commands type பண்ணும்போது பச்சை நிற text வரும். கடைசியா `uvicorn` command run பண்ணிட்டு "Application startup complete" என்ற message வரும்.

Backend will run at: **http://localhost:8000**

### Step 3: Run Frontend (Next.js)

Open **new terminal** and run:

```bash
cd ai-job-search-agent

# Install frontend dependencies
npm install

# Run frontend
npm run dev
```

Frontend will run at: **http://localhost:3000**

---

## 3. How to Open Database (PostgreSQL)

### Step 1: Install pgAdmin (Easiest way)

1. During PostgreSQL installation, **pgAdmin** also gets installed.
2. Open **pgAdmin 4** from Start Menu.
3. Login with password you created during PostgreSQL installation.

### Step 2: Create Database

1. Right click on **Databases** → **Create** → **Database**
2. Name it: `ai_job_agent`
3. Click **Save**

### Step 3: Run Queries

1. Click on your database `ai_job_agent`
2. Go to **Tools** → **Query Tool**
3. Paste any query and click **Execute** (▶ button)

**Example Query:**
```sql
SELECT * FROM users;
```

---

## 4. Grafana Setup (Logs + Performance Monitoring)

### Step 1: Install Grafana

**Easiest way (Docker):**

```bash
docker run -d \
  -p 3001:3000 \
  --name=grafana \
  grafana/grafana
```

Then open in browser: **http://localhost:3001**

**Screenshot Description**: 
Docker command run பண்ணிட்டு browser-ஐ open பண்ணி `http://localhost:3001` என்று type பண்ணும்போது Grafana login page வரும். அங்கே "Welcome to Grafana" என்று பெரிய heading இருக்கும்.

**Default Login:**
- Username: `admin`
- Password: `admin` (you will be asked to change it)

### Step 2: Add Prometheus Data Source

1. Go to **Connections** → **Data sources** → **Add data source**
2. Select **Prometheus**
3. URL: `http://host.docker.internal:9090` (or your Prometheus URL)
4. Click **Save & Test**

### Step 3: Import Dashboard

1. Go to **Dashboards** → **Import**
2. Upload the file: `backend/monitoring/grafana-dashboard.json`
3. Select your Prometheus data source
4. Click **Import**

Now you can see:
- Request rate
- Error rate
- AI processing time
- Active users
- Database connections

---

## Quick Commands Summary (Copy-Paste Ready)

### Local Development

```bash
# Terminal 1 - Backend
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# Terminal 2 - Frontend
cd ai-job-search-agent
npm install
npm run dev
```

### Production with Docker (Recommended)

```bash
docker-compose up --build
```

---

## Need Help?

- Backend API: http://localhost:8000/docs (Swagger UI)
- Frontend: http://localhost:3000
- Grafana: http://localhost:3001
- Database: Use pgAdmin

**ஏதாவது step-ல problem வந்தா**, exact error message-ஐ சொல்லுங்க. நான் help பண்றேன்!

---

**Document Version**: 1.0  
**Last Updated**: July 2026
