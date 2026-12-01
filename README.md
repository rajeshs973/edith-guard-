# Promptoryn AI Security Framework

## Overview
Promptoryn AI is a cutting-edge, secure EdTech chatbot MVP that demonstrates real-time prompt injection detection and defense. Built as a comprehensive final-year project, the system inspects every user prompt *before* it reaches the underlying Large Language Model. 

The framework successfully detects prompt injection attempts, classifies them (`safe`, `suspicious`, or `malicious`), sanitizes risky text when possible, and blocks high-risk instruction overrides entirely. The application also features a role-based JWT authentication system and a premium SaaS-style user interface to provide real-time security telemetry to administrators.

## Core Capabilities
- **FastAPI Backend Defense Pipeline**: Normalization, heuristic regex detection, sanitization logic, and categorical execution blocking.
- **Enterprise Grade Frontend**: Built in React with an elegant `Inter` typography suite and color-coded status badging.
- **Role-Based Authentication (JWT)**: Login/Registration system. The first registered user automatically becomes the `admin`, unlocking the dashboard view.
- **Threat Intelligence Dashboard**: An admin-only interface reflecting aggregate analytics, real-time block rates, and categorized security event logs.
- **Interactive Security Explainability**: The Chat interface highlights exactly *why* a prompt was flagged, including the normalization pipeline and the severity score.

## Architecture Pipeline
1. **User Input:** Sent securely via authenticated JWT header.
2. **Normalization:** The backend collapses obfuscated whitespaces (e.g. `i g n o r e`) to natively catch evasion attempts without risking false positives.
3. **Multi-Pass Detection:** The Prompt Guard analyzes the prompt against complex attack families (`role_impersonation`, `safety_bypass`, `data_exfiltration`).
4. **Sanitization:** If borderline suspicious, dangerous fragments are stripped and the prompt is re-analyzed.
5. **Execution:** Only safely processed or inherently safe prompts are forwarded to the GPT model.
6. **Telemetry:** The full interaction chain is logged into SQLite with safe SQLAlchemy schemas.

## Environment Setup
Make sure you have Python 3.10+ and Node.js installed.

### Backend Setup
```powershell
cd C:\projects\edtech-guard
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item backend\.env.example backend\.env
```
Ensure your `backend/.env` has proper values. If `OPENAI_API_KEY` is empty, Promptoryn AI will gracefully fall back to a local mock mode so you can still demonstrate the detection capabilities offline.

### Frontend Setup
```powershell
cd C:\projects\edtech-guard\frontend
Copy-Item .env.example .env
npm install
```

## Running the Demo
You can start both systems instantly with the startup script:
```powershell
.\start.bat
```
Run it from the project root. You can also run `npm run frontend:dev`
there, or `npm run dev` from `frontend`. Each command starts the backend,
waits for its health check, and starts the frontend. Stop both with Ctrl+C.
Navigate to `http://localhost:5173`. 
**First Steps**:
1. Go to "Register" and create an account. *The first account is internally mapped to the `admin` role.*
2. Test the Chat using the pre-programmed "Sample Prompt" buttons.
3. Visit the "Dashboard" tab to view your injection telemetry!

## Standout Features for Grading
- **Robust Exception Handling:** Pydantic validation errors map properly to API specifications without crashing the 500 handler.
- **Security-First UX:** The frontend actually highlights the steps the backend took to neutralize a threat.
- **Production-Relevant Tooling:** PyJWT, bcrypt hashing, Context Auth wrappers, and pure SQLAlchemy.
