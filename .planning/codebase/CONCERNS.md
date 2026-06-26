---
last_mapped_date: 2026-06-26
---

# Concerns and Technical Debt

This document outlines active technical debt, code fragilities, security considerations, and performance bottlenecks identified in the codebase.

## 1. Technical Debt & Code Drift

### Broken Legacy CLI Methods
- **`SpeechToTextService` Drift**:
  - `backend/main.py` (line 111) and `backend/test_stt.py` (line 22) attempt to invoke `stt_service.record_and_transcribe()`.
  - However, `SpeechToTextService` in `backend/services/speech_to_text_service.py` only defines `transcribe_file(self, audio_path: str) -> str`.
  - Running either of these CLI/utility scripts will result in an `AttributeError`.
- **`ElevenLabsService` Drift**:
  - `backend/main.py` (line 105) calls `tts_service.speak(ai_question)`.
  - However, `ElevenLabsService` in `backend/services/elevenlabs_service.py` only defines `generate_audio(self, text: str) -> bytes`.
  - Running the legacy CLI will result in an `AttributeError`.

## 2. Bugs & Fragile Areas

### In-Memory Session Storage
- The `active_sessions` cache in `backend/api.py` is stored in a global Python dictionary.
- **Reload Loss**: Under developer reloader mode (`uvicorn --reload`), saving any file wipes the memory, instantly killing all active candidate sessions and causing `404 Session not found` errors.
- **Memory Leak**: If a candidate closes their browser during an interview, the session remains in the `active_sessions` dictionary forever, as deletion is only executed upon hitting the final `/report` endpoint.

### Temporary File Cleanup Leaks
- In `backend/api.py`, temporary files are created for resume PDFs and audio WAV files.
- While `os.remove(tmp_path)` is called, a crash or exception occurring *before* that line will bypass deletion, resulting in orphaned files leaking in the system temporary directory.

## 3. Performance & Resource Bottlenecks

### Local Speech-to-Text Latency
- `faster-whisper` is configured to run on the `cpu` with `int8` quantization.
- Transcription time is proportional to CPU speed. On standard local machines, processing a 10-second response can take several seconds, breaking the flow of natural conversation.

### API Blocking and Lack of Streaming
- The frontend uploads a full audio recording at once and blocks until the backend transcribes, sends it to Gemini, runs TTS, and returns the response.
- This creates long user-facing delays. Implementing true WebSockets streaming for both audio transcription and voice synthesis is required for a premium voice experience.

## 4. Security & Configuration

- **API Keys**: `ELEVENLABS_API_KEY` is not set in `backend/.env`, causing ElevenLabs to output warnings and return empty audio bytes. The app falls back to silence gracefully, but candidate UX is degraded.
- **Missing Inputs Validation**: File uploads to `/api/interview/upload-resume` are not validated for size or MIME type (only `suffix=".pdf"` is appended in a tempfile), exposing the endpoint to potential denial-of-service (DoS) or file-based attacks.
