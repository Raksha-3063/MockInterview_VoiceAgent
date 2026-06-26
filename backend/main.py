import os
import sys
from datetime import datetime
from dotenv import load_dotenv
from models.interview_session import InterviewSession
from services.interview_service import InterviewService
from services.gemini_service import GeminiService
from services.report_service import ReportService
from services.speech_to_text_service import SpeechToTextService
from services.elevenlabs_service import ElevenLabsService
from services.resume_parser_service import ResumeParserService

def print_separator():
    print("\n" + "=" * 50 + "\n")

def main():
    # Load environment variables from .env
    load_dotenv()
    
    # Check if API key is set
    if not os.getenv("GEMINI_API_KEY"):
        print("ERROR: GEMINI_API_KEY is not set. Please add it to your .env file.")
        sys.exit(1)

    print("Welcome to InterviewVoice AI (Terminal Edition)!")
    print("Please select the role you are interviewing for:")
    print("1. Data Scientist")
    print("2. Data Analyst")
    print("3. Software Engineer")
    
    choice = input("\nEnter the number of your choice (1/2/3): ").strip()
    
    role_map = {
        "1": "Data Scientist",
        "2": "Data Analyst",
        "3": "Software Engineer"
    }
    
    role = role_map.get(choice)
    if not role:
        print("Invalid choice. Exiting.")
        sys.exit(1)
        
    print_separator()
    candidate_name = input("Enter your name: ").strip()
    if not candidate_name:
        candidate_name = "Candidate"
    
    print(f"\nStarting mock interview for: {role}")
    print("The AI will ask you 5 questions. Please speak your answers into the microphone.")
    print("Let's begin!")
    print_separator()
    
    print_separator()
    print("Optional: Personalize your interview.")
    resume_path = input("Enter the path to your PDF resume (or press Enter to skip): ").strip()
    resume_text = None
    
    # Initialize dependencies
    gemini_service = GeminiService()
    report_service = ReportService()
    tts_service = ElevenLabsService()
    resume_parser = ResumeParserService()
    
    if resume_path:
        print("Extracting resume...")
        resume_text = resume_parser.extract_text(resume_path)
        if resume_text:
            print("[Success] Resume loaded successfully! The AI will tailor questions to your experience.")
        else:
            print("[Warning] Failed to load resume. Falling back to generic interview.")

    try:
        stt_service = SpeechToTextService()
    except Exception as e:
        print(f"ERROR: Failed to initialize Speech-to-Text service: {e}")
        sys.exit(1)
        
    session = InterviewSession(
        candidate_name=candidate_name,
        role=role,
        date_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        resume_uploaded=bool(resume_text),
        resume_text=resume_text
    )
    
    # Initialize the InterviewService with dependencies injected
    interview_service = InterviewService(
        session=session,
        gemini_service=gemini_service,
        report_service=report_service
    )
    
    user_response = None
    
    # Loop for 5 questions
    for i in range(interview_service.max_questions):
        print(f"--- Question {i+1} of {interview_service.max_questions} ---")
        
        # Get question from AI
        ai_question = interview_service.get_next_question(user_response)
        print(f"\nInterviewer:\n{ai_question}\n")
        
        # Speak the question aloud
        tts_service.speak(ai_question)
        
        # Get user answer using Speech-to-Text
        user_response = ""
        while not user_response:
            print("Please speak your answer...")
            user_response = stt_service.record_and_transcribe()
            
            if not user_response:
                print("[Warning] Could not hear you clearly or an error occurred. Please try again.")
        
        print(f"You said: {user_response}")
        print_separator()
        
    print("Interview complete! The AI is now generating your feedback report. Please wait...\n")
    
    # After the 5th question's answer is recorded, generate feedback
    # We need to append the final answer to history before generating feedback
    interview_service.history.append({"speaker": "Candidate", "text": user_response})
    
    report_path = interview_service.generate_final_report()
    
    print(f"Success! Your feedback report has been saved to: {report_path}")
    print("Thank you for using InterviewVoice AI.")

if __name__ == "__main__":
    main()
