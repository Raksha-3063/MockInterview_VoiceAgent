# 🎙️ MockInterview_VoiceAgent

> **An AI-powered Voice Mock Interview Platform that conducts personalized interviews using Gemini 2.5 Flash, Faster-Whisper, and ElevenLabs, then generates comprehensive interview analytics and performance reports.**

---

## 🌟 Overview

InterviewVoice AI is a full-stack AI application that simulates real technical interviews through natural voice conversations.

The platform combines modern AI technologies to create an immersive interview experience where candidates can:

- 🎤 Speak naturally instead of typing
- 🧠 Receive intelligent follow-up questions powered by Gemini AI
- 📄 Upload resumes for personalized interviews
- 🔊 Interact with a human-like AI interviewer using ElevenLabs
- 📊 Receive detailed AI-generated interview evaluation reports

This project demonstrates modern AI Engineering principles including LLM orchestration, Speech-to-Text, Text-to-Speech, prompt engineering, and full-stack application development.

---

# 🚀 Features

## 🎤 Voice-Based Mock Interviews

- Real-time voice interaction
- AI interviewer with natural speech
- Automatic speech recognition
- Hands-free interview experience

---

## 🧠 AI Interview Engine

Powered by **Google Gemini 2.5 Flash**

- Dynamic interview questions
- Intelligent follow-up questions
- Context-aware conversations
- Multi-turn interview flow

---

## 📄 Resume-Based Personalization

Candidates can upload their resumes before the interview.

The AI automatically:

- Reads projects
- Identifies technical skills
- Understands work experience
- Personalizes interview questions

---

## 🧠 Conversational Memory

The interviewer remembers previous answers and asks progressively deeper follow-up questions instead of repeating topics.

---

## 📊 Professional Interview Report

Generates an AI evaluation including:

- Technical Knowledge
- Communication Skills
- Problem Solving
- Confidence
- Overall Score
- Strengths
- Weaknesses
- Suggestions
- Complete Interview Transcript

---

## 🎧 Speech-to-Text

Implemented using **Faster-Whisper**

- Local inference
- CPU optimized
- Offline transcription
- Low latency

---

## 🔊 Text-to-Speech

Powered by **ElevenLabs**

- Human-like AI voice
- Low latency speech synthesis
- Professional interview experience

---

# 🏗️ System Architecture

```text
                   Candidate

                       │

                       ▼

              React Frontend (Vite)

                       │

                   Axios API

                       │

                       ▼

               FastAPI Backend

                       │

     ┌─────────────────┼─────────────────┐

     ▼                 ▼                 ▼

Resume Parser     Gemini 2.5 Flash    Interview Engine

     │                 │                 │

     ▼                 ▼                 ▼

 Conversational Memory      AI Evaluation

                       │

         ┌─────────────┴─────────────┐

         ▼                           ▼

 Faster-Whisper             ElevenLabs

 (Speech-to-Text)         (Text-to-Speech)

                       │

                       ▼

            Professional Report Generator
```

---

# 🛠️ Tech Stack

## Frontend

- React 19
- Vite
- Tailwind CSS
- React Router
- Context API
- Axios

---

## Backend

- FastAPI
- Python 3.12
- Uvicorn
- Pydantic

---

## AI & Machine Learning

- Google Gemini 2.5 Flash
- Faster-Whisper
- ElevenLabs
- SpeechRecognition

---

## Document Processing

- PyPDF
- python-dotenv

---

## Development Tools

- Git
- GitHub
- VS Code

---

# 📂 Project Structure

```text
MockInterview_VoiceAgent/

│
├── backend/
│   ├── api.py
│   ├── services/
│   ├── prompts/
│   ├── reports/
│   ├── models/
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── pages/
│   │   ├── services/
│   │   └── App.jsx
│   ├── package.json
│   └── vite.config.js
│
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/Raksha-3063/MockInterview_VoiceAgent.git

cd MockInterview_VoiceAgent
```

---

## Backend Setup

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY

ELEVENLABS_API_KEY=YOUR_ELEVENLABS_API_KEY
```

Run Backend

```bash
uvicorn api:app --reload
```

Backend URL

```
http://localhost:8000
```

Swagger Documentation

```
http://localhost:8000/docs
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend URL

```
http://localhost:5173
```

---

# 🔄 Interview Workflow

```text
Upload Resume

        │

        ▼

Resume Parsing

        │

        ▼

Gemini Generates Question

        │

        ▼

ElevenLabs Speaks

        │

        ▼

Candidate Answers

        │

        ▼

Faster-Whisper Transcribes

        │

        ▼

Gemini Evaluates

        │

        ▼

Conversation Memory Updated

        │

        ▼

Next Question

        │

        ▼

Professional Interview Report
```

---

# 💡 Future Enhancements

- Video interview support
- Coding interview mode
- Emotion analysis
- HR interview mode
- Multi-language interviews
- User authentication
- Cloud deployment
- Interview history dashboard
- AI interview difficulty levels

---

# 🎯 Learning Outcomes

This project demonstrates:

- AI Engineering
- Large Language Model Integration
- Prompt Engineering
- Speech-to-Text Systems
- Text-to-Speech Systems
- REST API Development
- React Frontend Development
- FastAPI Backend Development
- Resume Parsing
- Context Management
- Modular Software Architecture
- End-to-End AI Workflow Design

---

# 👩‍💻 Author

## Raksha C C

Computer Science Engineering Student | AI & Data Science Enthusiast

**GitHub:** https://github.com/Raksha-3063

**LinkedIn:** https://www.linkedin.com/in/raksha-cc/

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!

It motivates me to build more AI-powered open-source projects.
