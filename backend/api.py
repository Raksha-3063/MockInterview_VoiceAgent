import os
import uuid
import tempfile
import base64
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

from models.interview_session import InterviewSession
from services.interview_service import InterviewService
from services.gemini_service import GeminiService
from services.report_service import ReportService
from services.speech_to_text_service import SpeechToTextService
from services.elevenlabs_service import ElevenLabsService
from services.resume_parser_service import ResumeParserService

from dotenv import load_dotenv

load_dotenv()
app = FastAPI(title="InterviewVoice AI API")

# Configure CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global in-memory storage for active sessions
# In production, use Redis or a database
active_sessions = {}
gemini_svc = GeminiService()
report_svc = ReportService()
stt_svc = SpeechToTextService()
tts_svc = ElevenLabsService()
resume_svc = ResumeParserService()

@app.get("/api/health")
def health_check():
    return {"status": "ok"}

@app.post("/api/interview/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(await file.read())
            tmp_path = tmp.name
        
        text = resume_svc.extract_text(tmp_path)
        os.remove(tmp_path)
        return {"resume_text": text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/interview/start")
def start_interview(candidate_name: str = Form(...), role: str = Form(...), resume_text: str = Form(None)):
    from datetime import datetime
    session_id = str(uuid.uuid4())
    
    session = InterviewSession(
        candidate_name=candidate_name,
        role=role,
        date_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        resume_uploaded=bool(resume_text),
        resume_text=resume_text
    )
    
    interview_svc = InterviewService(
        session=session,
        gemini_service=gemini_svc,
        report_service=report_svc
    )
    
    # Get the very first question
    first_question = interview_svc.get_next_question(user_response=None)
    audio_bytes = tts_svc.generate_audio(first_question)
    
    active_sessions[session_id] = interview_svc
    
    return {
        "session_id": session_id,
        "question": first_question,
        "audio_base64": base64.b64encode(audio_bytes).decode("utf-8") if audio_bytes else None,
        "question_number": interview_svc.current_question_number - 1,
        "max_questions": interview_svc.max_questions
    }

@app.post("/api/interview/answer")
async def submit_answer(session_id: str = Form(...), audio_file: UploadFile = File(...)):
    if session_id not in active_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
        
    interview_svc = active_sessions[session_id]
    
    # Save audio temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(await audio_file.read())
        tmp_path = tmp.name
        
    # STT
    transcription = stt_svc.transcribe_file(tmp_path)
    os.remove(tmp_path)
    
    if not transcription:
        return {"error": "Could not understand audio", "transcription": ""}
        
    # Get Next Question
    next_question = interview_svc.get_next_question(user_response=transcription)
    audio_bytes = tts_svc.generate_audio(next_question)
    
    return {
        "transcription": transcription,
        "next_question": next_question,
        "audio_base64": base64.b64encode(audio_bytes).decode("utf-8") if audio_bytes else None,
        "question_number": interview_svc.current_question_number - 1,
        "is_complete": interview_svc.current_question_number > interview_svc.max_questions
    }

@app.get("/api/interview/report/{session_id}")
def get_report(session_id: str):
    if session_id not in active_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
        
    interview_svc = active_sessions[session_id]
    report_path = interview_svc.generate_final_report()
    
    # Read the generated markdown
    with open(report_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    # Free memory
    del active_sessions[session_id]
    
    return {"report_markdown": content}
