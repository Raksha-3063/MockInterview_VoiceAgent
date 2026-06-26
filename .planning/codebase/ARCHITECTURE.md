---
last_mapped_date: 2026-06-26
---

# Architecture

The application is structured as a client-server architecture consisting of a **React Single Page Application (SPA)** frontend and a **FastAPI** backend service.

## 1. Presentation & Client Layer (Frontend)

The frontend is a React application built with Vite and TailwindCSS:
- **Routing & Navigation**: Handled client-side using `react-router-dom` in `frontend/src/App.jsx`.
- **Global State Management**: `frontend/src/context/InterviewContext.jsx` manages session details (ID, name, role), current question state, playback operations (e.g., base64 audio play via `new Audio()`), loading spinners, and errors.
- **Pages**:
  - `LandingPage` (`frontend/src/pages/Landing/index.jsx`): Welcome screen.
  - `SetupInterview` (`frontend/src/pages/Setup/index.jsx`): Gathers candidate metadata and optional PDF resume, initiating the interview session.
  - `VoiceInterview` (`frontend/src/pages/Interview/index.jsx`): Real-time voice loop. Uses browser `navigator.mediaDevices.getUserMedia` and `MediaRecorder` to record audio answers, sending WAV blobs to the server.
  - `ReportViewer` (`frontend/src/pages/Report/index.jsx`): Displays final analytics report in Markdown.
- **HTTP Client**: `frontend/src/services/api.js` defines axios calls mapped to backend endpoints.

## 2. API & Routing Layer (Backend)

The API layer is exposed in `backend/api.py` using FastAPI:
- **CORS Middleware**: Configured to allow communication from the frontend origin `http://localhost:5173`.
- **Session Cache**: Global in-memory dictionary `active_sessions` maps `session_id` to individual `InterviewService` instances to maintain state across HTTP requests.
- **Endpoints**:
  - `GET /api/health`: Basic health check.
  - `POST /api/interview/upload-resume`: Accepts PDF file upload, saves to temporary path, extracts text via `ResumeParserService`, and returns extracted text.
  - `POST /api/interview/start`: Generates UUID `session_id`, constructs `InterviewSession` dataclass, initializes `InterviewService` instance, fetches the first question, generates TTS audio, registers session in `active_sessions`, and returns session state + base64 encoded audio.
  - `POST /api/interview/answer`: Receives `session_id` and audio file. Saves audio, calls `SpeechToTextService` to transcribe, feeds transcription to `InterviewService` to evaluate and generate the next question (or mark as complete), generates TTS audio, and returns results.
  - `GET /api/interview/report/{session_id}`: Instructs `InterviewService` to build final report, reads the resulting file, deletes the session from `active_sessions` cache, and returns report markdown.

## 3. Business Logic & Service Layer (Backend)

- **`InterviewService`** (`backend/services/interview_service.py`):
  - Coordinates the interview logic.
  - Maintains session history (`history` list) and structured candidate facts (`facts` list) in memory.
  - Formats LLM prompts and handles JSON parsing of structured outputs from Gemini.
- **`GeminiService`** (`backend/services/gemini_service.py`):
  - Interacts with Google's Gemini SDK.
  - Wraps API calls in safety wrappers to handle exceptions.
- **`ReportService`** (`backend/services/report_service.py`):
  - Formats structured evaluation data into a 13-section professional markdown report.
  - Writes reports to the server's `reports/` directory.
- **`SpeechToTextService`** (`backend/services/speech_to_text_service.py`):
  - Runs local faster-whisper transcription on incoming WAV files.
- **`ElevenLabsService`** (`backend/services/elevenlabs_service.py`):
  - Queries the ElevenLabs API for text-to-speech audio generation.
- **`ResumeParserService`** (`backend/services/resume_parser_service.py`):
  - Parses uploaded PDF resumes using `pypdf`.

## 4. Data Layer & Models (Backend)

- **`InterviewSession`** (`backend/models/interview_session.py`):
  - Dataclass holding candidate name, target role, date/time, and resume text content.
