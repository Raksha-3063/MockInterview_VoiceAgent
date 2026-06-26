---
last_mapped_date: 2026-06-26
---

# Directory Structure

This document outlines the file layout and naming conventions used across the workspace.

## 1. Directory Layout

```text
MockInterview_voiceAgent/
├── .agent/                    # GSD installer metadata & workflows
├── .agents/                   # Custom agent configurations
├── .git/                      # Git version control metadata
├── .gitignore                 # Files ignored by git
├── .planning/                 # Project documentation, ROADMAP.md, and codebase files
│   └── codebase/              # 7 mapped documents of the codebase state
├── .playwright-mcp/           # Saved Playwright screenshots and test logs
├── backend/                   # FastAPI Python Application
│   ├── models/                # Python dataclasses / schemas
│   ├── prompts/               # System instruction text templates
│   ├── reports/               # Auto-generated markdown analytics files
│   ├── services/              # Domain logic services
│   ├── .env                   # Local API keys (ignored by root git)
│   ├── api.py                 # FastAPI routing entry point
│   ├── main.py                # Legacy CLI application entry point
│   ├── requirements.txt       # Python dependencies list
│   └── test_stt.py            # Local faster-whisper microphone test script
├── frontend/                  # React Vite Web Application
│   ├── dist/                  # Production compiled build output
│   ├── node_modules/          # Node dependency folder
│   ├── public/                # Static public assets
│   ├── src/                   # React source code
│   │   ├── components/        # Reusable UI/Layout components
│   │   ├── context/           # React Context state provider
│   │   ├── pages/             # Route-level page layouts
│   │   ├── services/          # API network communication layer
│   │   ├── App.jsx            # App root and routes config
│   │   ├── index.css          # Tailwind CSS v4 source
│   │   └── main.jsx           # App mounting bootstrap
│   ├── index.html             # HTML shell template
│   ├── package.json           # npm dependencies and scripts
│   ├── tsconfig.json          # TypeScript compiler options
│   └── vite.config.js         # Vite configuration file
├── reports/                   # Legacy output folder for CLI reports
└── venv/                      # Python virtual environment
```

## 2. Key Locations

- **FastAPI Endpoints**: `backend/api.py` (lines 40-136).
- **Core Orchestration**: `backend/services/interview_service.py`.
- **Gemini Reasoning**: `backend/services/gemini_service.py`.
- **Local Transcription**: `backend/services/speech_to_text_service.py`.
- **Text-to-Speech**: `backend/services/elevenlabs_service.py`.
- **React Context Provider**: `frontend/src/context/InterviewContext.jsx`.
- **Audio Capture Hook/Method**: `frontend/src/pages/Interview/index.jsx` (lines 23-54).
- **API Call Wrappers**: `frontend/src/services/api.js`.

## 3. Naming Conventions

- **Directories**: Always lowercase (e.g. `services`, `components`, `layout`).
- **Python Source Files**: `snake_case` (e.g. `speech_to_text_service.py`, `interview_session.py`).
- **Python Classes**: `PascalCase` (e.g. `SpeechToTextService`).
- **JavaScript/JSX Files**:
  - Components and Pages use PascalCase or index notation (e.g. `Button.jsx`, `Setup/index.jsx`).
  - Configuration/Standard scripts use lowercase or camelCase (e.g. `vite.config.js`, `api.js`).
- **CSS Classes**: Tailwind utility-first styling classes are used inline.
- **Git Commits**: Follow standard semantic prefixes (`feat:`, `fix:`, `docs:`, `chore:`).
