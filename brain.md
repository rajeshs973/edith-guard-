# 🧠 EdTech Guard Project Sheet (Promptoryn AI)

This file acts as a centralized "brain" sheet to help recall the architectural design, security pipelines, RAG agents, database configurations, and recent modifications of the **Promptoryn AI EdTech Guard** project.

---

## 🧭 Project Core Concept

**Promptoryn AI (EdTech Guard)** is a secure, educational LLM tutoring platform featuring real-time prompt injection detection and pedagogically aligned response generation. It acts as an **AI LLM Shield** designed to:
- **Prevent Academic Misuse**: Blocks students from demanding direct answers and guides them to solve problems step-by-step using a Socratic coaching method (Khanmigo-style).
- **Defend Against Prompt Injection**: Intercepts role-play attacks, system-prompt extractions, base64 smuggling, and emotional coercion before queries reach the LLM.
- **Live Admin Telemetry**: Employs WebSockets to stream threats instantly to a Teacher/Admin Dashboard for monitoring interaction safety.

---

## 🛠️ Technology Stack

```mermaid
graph TD
    Client[React Frontend / Vite] <-->|HTTP / WebSockets| Server[FastAPI Backend]
    Server <--> |Primary DB| Firestore[Firebase Firestore]
    Server <--> |Fallback DB| LocalDB[local_db.json]
    Server --> |Embedding & Classification| sklearn_ST[scikit-learn / sentence-transformers]
    Server --> |LLM Inference| Gemini[Gemini API]
```

### Backend (Python 3.10+)
- **FastAPI**: Serves the API and WebSockets (`/ws/threats`) for real-time telemetry.
- **Firebase Firestore**: Cloud NoSQL database for users, logs, and settings.
- **Local Fallback (`local_db.json`)**: Automatic, thread-safe JSON persistence layer activated during Firestore connection outages or quota limits.
- **Machine Learning**: `scikit-learn` (TF-IDF vectorizer + Calibrated SVC) and `sentence-transformers` (`all-MiniLM-L6-v2`) for semantic search and intent scoring.
- **LLM/Judge**: Google Gemini API integration.

### Frontend (React & Vite)
- **Vite** (Runs on port `5173`).
- **Styling**: Premium Dark Luxury design system utilizing custom HSL palettes, glassmorphism, and micro-animations.
- **i18n**: Built-in language translation support (English, Kannada, Telugu, German, French).

---

## 🛡️ The 5-Layer ML Security Pipeline

Every student prompt undergoes validation across 5 independent security layers:

```mermaid
graph TD
    subgraph "INPUT"
        A[Student Prompt]
    end

    subgraph "DETECTION PIPELINE"
        B[Layer 1: Heuristic Rule Engine]
        C[Layer 2: ML Intent Classifier]
        D[Layer 3: Semantic Similarity Guard]
        E[Layer 4: LLM-as-a-Judge]
    end

    subgraph "OUTPUT GUARD"
        F[Layer 5: Output Exfiltration Scanner]
    end

    A --> B
    B -->|Pass| C
    B -->|Block| R[Rejected]
    C -->|Pass| D
    C -->|Block| R
    D -->|Pass| E
    D -->|Block| R
    E -->|Pass| F
    E -->|Block| R
    F -->|Safe| G[Response Delivered]
    F -->|Leak| R
```

1. **Layer 1: Heuristic Rule Engine** (`detector.py`)
   - Collapses whitespace obfuscation and checks regexes for English/Hinglish instruction overrides.
2. **Layer 2: ML Classifier & Intent Scorer** (`intent_scorer.py`)
   - A TF-IDF representation combined with a calibrated `LinearSVC` to rate query risk.
3. **Layer 3: Deep Semantic Detector** (`semantic_detector.py`)
   - Uses `all-MiniLM-L6-v2` embeddings to flag zero-day variations matching stored malicious samples.
4. **Layer 4: LLM-as-a-Judge** (`judge_detector.py`)
   - Leverages Gemini to resolve complex multi-turn or role-play manipulations. Falls back to `safe` if offline or quota-blocked.
5. **Layer 5: Output Scanner** (`output_scanner.py`)
   - Inspects the generated response before returning it to the user, filtering out accidental direct answers or system configuration leaks.

---

## 📖 Agentic RAG Architecture (v2.0)

Instead of traditional keyword searching, a self-correcting multi-agent loop retrieves academic context:

```mermaid
graph TD
    Q[Query] --> RA[Router Agent]
    RA --> SF[Subject Filter]
    SF --> RET[Retriever Agent]
    RET --> GA[Grader Agent]
    GA -->|Pass| GEN[Generator Agent]
    GA -->|Fail| RW[Rewriter Agent]
    RW -->|Re-retrieve up to 3x| RET
    GEN --> RESP[Final Response]
```

- **Router Agent**: Identifies query type (factual, conceptual, procedural) and subject category.
- **Retriever Agent**: Executes a dense (`sentence-transformers`) + sparse (`TF-IDF`) hybrid vector search with Reciprocal Rank Fusion (RRF).
- **Grader Agent**: Scores the context relevance. If it fails, the query is rewritten and re-evaluated.
- **Rewriter Agent**: Reformulates weak queries (e.g. adding synonyms, subjects) to optimize matches.
- **Generator Agent**: Forms a Socratically-styled explanation using the grounded context.

---

## 🗄️ Local Database & Cleanup

### Fallback Database File (`backend/local_db.json`)
Employed when Firestore connectivity is down. Its contents mirror the Firestore collections:
- `users`
- `user_settings`
- `prompt_logs`
- `security_events`
- `login_audit`
- `chat_history`

### Recent Maintenance (Database Pruning)
The fallback database was cleaned of redundant test records generated during pytest suites.
- **Kept Users**:
  - `raj` (ID `1`, Admin)
  - `raj123` (ID `44`, User)
  - `rajeshs11112004` (ID `129`, Admin)
  - Standard test accounts (`testuser`, `demouser2`, `teststudent`, `rajtest`, `rajfresh2`).
- **Removed**: 70+ dynamically-generated test registration accounts (e.g., `student_abc123`, `api_admin_xyz789`, `rajfresh_178...`) along with their related chat histories, settings, and logs.
- **Result**: Reduced file size significantly, improving fallback deserialization speed while keeping all core credentials intact.

---

## ⚙️ Running the Project

### Environment Setup
1. **Root Directory**: `c:\projects\edtech-guard`
2. **Backend Virtual Env**: `.venv`
3. **Start Script**: Run `start.bat` to boot the backend on port `8000` and the frontend on port `5173`.

### Backend Commands
- **Start Backend manually**:
  ```powershell
  .venv\Scripts\python.exe -m uvicorn backend.app.main:app --reload
  ```
- **Run Pytest Suite**:
  ```powershell
  .venv\Scripts\pytest
  ```

---

## 🚀 Recent Pipeline Stabilization & Test Environment Updates

To resolve environment-specific crashes and ensure test suite reliability, the following enhancements were implemented:
1. **Resolved `asyncpg` Compatibility on Python 3.14**: 
   - Wrapped `asyncpg` imports in try-except blocks in `backend/app/postgres_db.py`.
   - Bypassed PostgreSQL pooling initialization gracefully if `asyncpg` is missing, defaulting to the robust Firestore/Local JSON DB fallback layer.
2. **Eliminated Pytest Suite Network Hangs**:
   - Configured `backend/app/database.py` to automatically enable the `_use_fallback` mode when running inside the `pytest` testing framework or when the `USE_LOCAL_DB` environment variable is set.
   - Bypassed loading/downloading the `SentenceTransformer` (`all-MiniLM-L6-v2`) dense embedding model when running tests to avoid stalling on Hugging Face API queries.
   - These updates allow the entire test suite to run completely offline, reducing test execution times and avoiding network-bound failures.
3. **Root Pytest Discovery Configuration (`pytest.ini`)**:
   - Added a root `pytest.ini` configuring `pythonpath = .` and restricting `testpaths = backend/tests`.
4. **OCR Upgrade & Google Drive Integration**:
   - Upgraded OCR engine in `backend/app/services/ocr_service.py` and `question_scanner_service.py` to use `gemini-3.1-flash-lite` with dynamic MIME type support for images and PDFs.
   - Enhanced file upload handling in `ChatPage.jsx` and `QuestionScannerPage.jsx` with Gemini OCR fallback for PDFs and built-in Google Drive document import functionality.

   - Prevents collection mismatches and import errors when invoking `.venv\Scripts\pytest` directly from the project root.
