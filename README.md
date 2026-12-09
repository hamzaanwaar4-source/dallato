# TARA Agent Hub (Dallato)

Full-stack platform combining a Next.js frontend (`tara-agent-hub`) and a Django backend (`TARA_Platform`).

## Repository Structure

```
dallato/
├── backend/
│   └── TARA_Platform/    # Django REST API (agency, agent, chatbot, mcp_server, user)
└── frontend/             # Next.js 16 + React 19 + Tailwind CSS frontend
```

## Quick Start

### 1. Backend (`backend/TARA_Platform`)

```bash
cd backend/TARA_Platform
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python3 manage.py migrate
python3 manage.py runserver
```

### 2. Frontend (`frontend`)

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000` in your browser.

## API Documentation

Postman collections are available in:
- `backend/TARA NEW.postman_collection.json`
- `frontend/tara-project.postman_collection.json`
- `frontend/API_SPEC.md`
