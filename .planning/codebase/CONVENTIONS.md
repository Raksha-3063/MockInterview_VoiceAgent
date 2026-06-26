---
last_mapped_date: 2026-06-26
---

# Code Conventions

This document details the styling, architectural patterns, and error handling conventions used across the codebase.

## 1. Code Style and Naming

### Python (Backend)
- **Naming**: Follows standard PEP 8 naming conventions.
  - Classes: `PascalCase` (e.g. `ElevenLabsService`, `SpeechToTextService`).
  - Functions, Methods, and Variables: `snake_case` (e.g. `get_next_question`, `transcribe_file`, `session_id`).
- **Typing**: Basic type hints are used on public methods (e.g. `def transcribe_file(self, audio_path: str) -> str:`).

### JavaScript/JSX (Frontend)
- **Naming**:
  - React Component Files & Component Names: `PascalCase` (e.g. `Navbar.jsx`, `Button.jsx`).
  - Vanilla JS Files & Utility Functions: `camelCase` (e.g. `api.js`, `startInterview`).
- **Syntactic Style**:
  - Modern Functional Components with ES6 arrow syntax (e.g. `export const SetupInterview = () => { ... }`).
  - Uses standard hook-driven state management (`useState`, `useRef`, `useContext`).

## 2. Architectural Patterns

### Dependency Injection / Separation of Concerns
- **Singleton Services**: Heavyweight services (`GeminiService`, `SpeechToTextService`, etc.) are initialized once at application startup in `backend/api.py`.
- **Constructor Injection**: Injected into `InterviewService` during instantiation.
- **Client Decoupling**: Frontend components do not make direct Axios queries. Instead, they interact via abstract functions defined in `frontend/src/services/api.js`.

### Configuration and Environment
- Backend environment values (`GEMINI_API_KEY`, `ELEVENLABS_API_KEY`) are accessed via `os.getenv` and loaded dynamically via `dotenv`.

### Memory Caching of Prompts
- Prompts inside `backend/prompts/` are cached in memory in the `InterviewService` constructor to avoid repeated disk reads during active loops.

## 3. Error Handling and Resilience

### Backend
- **Service Resilience**: API calls in `GeminiService` and `ElevenLabsService` are wrapped in try-except blocks. They return default/fallback strings or empty bytes on network failure or rate limits instead of crashing the process.
- **FastAPI Endpoints**: Uses try-except blocks in routes (e.g. `/upload-resume`) to catch service errors and raise standard `HTTPException(status_code=500, detail=str(e))` messages.

### Frontend
- **State-driven Warnings**: Network functions are executed inside try-catch blocks. If a request fails, the catch block sets the `error` state in `InterviewContext`, which displays a banner to the user.
