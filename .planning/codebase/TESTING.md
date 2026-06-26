---
last_mapped_date: 2026-06-26
---

# Testing

This document describes the current testing strategies, tools, and test coverage in the project.

## 1. Automated Testing Frameworks

- **Backend**: Currently, there is no automated testing suite (e.g. `pytest` or `unittest`) configured. There is no `tests/` directory in the backend.
- **Frontend**: There are no unit or component test frameworks (e.g. `Vitest`, `Jest`, or `React Testing Library`) configured in the frontend application.

## 2. Utility and Manual Verification Scripts

### Local Audio Transcription Verification
- **File**: `backend/test_stt.py`
- **Purpose**: Verifies that the local `SpeechToTextService` is correctly loading the `faster-whisper` model (`base.en`) and transcribing audio from the microphone.
- **Execution**: Run directly via Python to test system audio drivers and whisper capabilities:
  ```bash
  python backend/test_stt.py
  ```

## 3. Manual Verification Process

General verification is completed end-to-end by running both applications concurrently and verifying in a web browser:
1. **Start Backend**:
   ```bash
   cd backend
   uvicorn api:app --reload
   ```
2. **Start Frontend**:
   ```bash
   cd frontend
   npm run dev
   ```
3. **User Flow Testing**:
   - Open `http://localhost:5173`.
   - Submit the configuration form (with or without resume PDF).
   - Test audio recording/submission on the `/interview` page.
   - Verify report output rendering on the `/report` page.
