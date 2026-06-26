import os
import sys
from dotenv import load_dotenv
from services.interview_service import InterviewService
from services.gemini_service import GeminiService
from services.report_service import ReportService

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
    print(f"Starting mock interview for: {role}")
    print("The AI will ask you 5 questions. Please type your answers and press Enter.")
    print("Let's begin!")
    print_separator()
    
    # Initialize dependencies
    gemini_service = GeminiService()
    report_service = ReportService()
    
    # Initialize the InterviewService with dependencies injected
    interview_service = InterviewService(
        role=role,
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
        
        # Get user answer (except after the final question, although we don't strictly need 
        # to answer the 5th question if it's the end, but usually interviews require answering it.)
        user_response = input("Your answer: ").strip()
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
