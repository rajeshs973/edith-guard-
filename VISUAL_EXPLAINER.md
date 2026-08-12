# Layer 6: Visual Explanation Generator (Gemini)

## Overview
This feature introduces **Layer 6** to the EdTech Guard tutoring pipeline. It acts as an optional, non-blocking side-branch that takes abstract textual tutoring responses (Layer 5) and generates a concrete, textbook-style illustration using the **Gemini 2.5 Flash Image** model.

## Architecture
```
Layer 1: Security Scanner
  ↓
Layer 3: RAG Retrieval
  ↓
Layer 5: LLM Generator (Text) ──> (Frontend renders text)
  │                                    │
  │ (User clicks "Show Diagram")       │
  ↓                                    ↓
Layer 6: Visual Explainer (POST /api/v1/explain/visual)
```

## How to use
1. **Environment Variables**: Add `GEMINI_API_KEY` to your `.env` file.
2. **Include Route**: In your FastAPI `main.py`, include the new router:
   ```python
   from backend.app.routes.visual_explain import router as visual_explain_router
   app.include_router(visual_explain_router, prefix="/api/v1", tags=["Visual"])
   ```
3. **Frontend Integration**: Drop the `<VisualExplainButton />` component into the chat UI directly beneath the AI's text response, passing the existing RAG context and query string.

## Reliability
- The image generation request is capped at a 15-second timeout.
- It utilizes `fallback_text_only` status upon failure, ensuring that an image generation error never breaks the student's learning session.
