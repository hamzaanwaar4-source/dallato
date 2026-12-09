# TARA Platform Backend

Django REST Framework backend for TARA Agent Hub.

## Apps

- `user/` — Custom user model, roles (`PLATFORM_SUPERADMIN`, `AGENCY_ADMIN`, `AGENCY_AGENT`), password reset tokens
- `agency/` — Agency management
- `agent/` — Agent definitions and workflows
- `chatbot/` — Chatbot logic and integrations
- `mcp_server/` — MCP server endpoints
- `utils/` — Shared utilities

## Local Setup

```bash
cd TARA_Platform
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python3 manage.py migrate
python3 manage.py runserver
```
