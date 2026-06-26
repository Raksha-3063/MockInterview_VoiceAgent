---
last_mapped_date: 2026-06-26
---

# Tech Stack

This document outlines the technology stack, runtimes, dependencies, and configuration used across the application. The project is split into a **Frontend** React web application and a **Backend** FastAPI Python application.

## 1. Backend Stack

- **Language**: Python 3.12+
- **Runtime**: CPython (standard Python environment)
- **Virtual Environment**: Native `venv`
- **Web Framework**: FastAPI (v0.x) with Uvicorn as the ASGI server.
- **AI Core Reasoning**:
  - `google-genai` (v2.9.0): For interacting with Google's Gemini models for AI reasoning.
- **Speech-to-Text (STT)**:
  - `faster-whisper`: Fast local transcription engine utilizing CTranslate2 and a Whisper model (configured to `base.en`).
  - `SpeechRecognition`: Audio recording and processing utilities.
- **Text-to-Speech (TTS)**:
  - `elevenlabs` (v2.54.0): For generating professional audio files (defaulting to the Rachel voice `21m00Tcm4TlvDq8ikWAM`).
- **File Parsing & Utilities**:
  - `pypdf`: For PDF resume parsing and text extraction.
  - `python-dotenv`: For loading configuration environment variables.
  - `websockets` (v16.0): Underlying websocket libraries for streaming capabilities.
  - `pyaudio` (v0.2.14): Native audio capture/recording (primarily used by the legacy CLI client).

## 2. Frontend Stack

- **Language**: JavaScript (ES modules)
- **Framework**: React 19
- **Build Tool & Dev Server**: Vite (v8.1.0)
- **CSS & Styling**: TailwindCSS (v4.3.1) configured via `@tailwindcss/vite` and Autoprefixer.
- **Routing**: React Router DOM (v7.18.0)
- **HTTP Client**: Axios (v1.18.1)
- **Icon Library**: Lucide React (v1.21.0)

## 3. Configuration

- **Backend Configuration**:
  - Environment variables are loaded from `backend/.env` using `python-dotenv`.
  - Keys needed:
    - `GEMINI_API_KEY`: API key for Google Gemini model access.
    - `ELEVENLABS_API_KEY`: API key for ElevenLabs TTS generation.
- **Frontend Configuration**:
  - API base URL is configured in `frontend/src/services/api.js` pointing to `http://localhost:8000/api`.
