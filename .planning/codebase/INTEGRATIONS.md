---
last_mapped_date: 2026-06-26
---

# External Integrations

This document describes the external services, APIs, databases, and authentication mechanisms integrated into the application.

## 1. APIs

### Google Gemini API
- **Purpose**: Powering the AI reasoning engine for interview question generation, response analysis, and final feedback report generation.
- **SDK**: `google-genai` (official Google GenAI Python SDK).
- **Service Integration**: Initialized in `backend/services/gemini_service.py` using the environment variable `GEMINI_API_KEY`.
- **Model Configured**: `gemini-2.5-flash`.
- **Endpoints**:
  - `generate_first_question`: Generates the opening interview question.
  - `generate_next_response`: Evaluates the candidate's last answer and returns a contextual follow-up question.
  - `generate_feedback`: Evaluates the full conversation transcript to generate structured feedback.

### ElevenLabs API
- **Purpose**: Converting text questions into realistic speech audio files.
- **SDK**: `elevenlabs` official client library.
- **Service Integration**: Initialized in `backend/services/elevenlabs_service.py` using `ELEVENLABS_API_KEY`.
- **Model Configured**: `eleven_monolingual_v1` with voice `21m00Tcm4TlvDq8ikWAM` (Rachel).
- **Endpoints**:
  - `generate_audio`: Synthesizes input text to voice and returns the MP3 bytes.

## 2. Local Integrated Services (No External Network Call)

### Faster-Whisper (STT)
- **Purpose**: Local Speech-to-Text translation of recorded candidate answers.
- **Implementation**: `backend/services/speech_to_text_service.py` utilizing the `WhisperModel` library.
- **Model Configured**: `base.en` running locally on the CPU with `int8` quantization.

### PDF parser
- **Purpose**: Local resume text extraction.
- **Implementation**: `backend/services/resume_parser_service.py` using `pypdf.PdfReader` to extract text from temporary PDF uploads.

## 3. Storage and State Management

- **Session State**: In-memory dictionary `active_sessions` stored globally inside `backend/api.py`.
- **Persistence**: Final feedback reports are saved as Markdown files (`.md`) inside the `backend/reports/` directory on the server filesystem.
