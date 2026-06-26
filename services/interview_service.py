import os
from services.gemini_service import GeminiService
from services.report_service import ReportService

class InterviewService:
    def __init__(self, role: str, gemini_service: GeminiService, report_service: ReportService, resume_text: str = None):
        self.role = role
        self.gemini_service = gemini_service
        self.report_service = report_service
        self.resume_text = resume_text
        
        self.max_questions = 5
        self.current_question_number = 1
        
        # Keep a transcript of what was said for Gemini context and feedback
        self.history = []
        
        # Cache prompts in memory upon initialization
        self.prompts_cache = {
            "interviewer": self._load_prompt("interviewer_prompt.txt"),
            "feedback": self._load_prompt("feedback_prompt.txt")
        }

    def _load_prompt(self, filename: str) -> str:
        prompt_path = os.path.join(os.path.dirname(__file__), "..", "prompts", filename)
        with open(prompt_path, "r", encoding="utf-8") as f:
            return f.read()

    def format_history(self) -> str:
        if not self.history:
            return "No previous conversation."
        
        formatted = []
        for entry in self.history:
            formatted.append(f"{entry['speaker']}: {entry['text']}")
        return "\n\n".join(formatted)

    def get_next_question(self, user_response: str = None) -> str:
        """
        Retrieves the next question from Gemini based on the conversation history.
        If user_response is None, it means this is the first question.
        """
        if user_response:
            self.history.append({"speaker": "Candidate", "text": user_response})

        interviewer_prompt_template = self.prompts_cache["interviewer"]
        
        # Prepare resume context string
        resume_context = ""
        if self.resume_text:
            resume_context = f"\nCandidate's Resume Text for Personalization:\n---\n{self.resume_text}\n---\n"

        # Fill in the placeholders
        prompt_text = interviewer_prompt_template.format(
            role=self.role,
            question_number=self.current_question_number,
            history=self.format_history(),
            user_response=user_response if user_response else "N/A - Start the interview with the first question.",
            resume_context=resume_context
        )

        if self.current_question_number == 1:
            ai_response = self.gemini_service.generate_first_question(prompt_text)
        else:
            ai_response = self.gemini_service.generate_next_response(prompt_text)

        self.history.append({"speaker": "Interviewer", "text": ai_response})
        self.current_question_number += 1
        
        return ai_response

    def generate_final_report(self) -> str:
        """
        Called after all questions have been asked. Uses the feedback prompt to evaluate the candidate.
        """
        feedback_prompt_template = self.prompts_cache["feedback"]
        
        prompt_text = feedback_prompt_template.format(
            role=self.role,
            transcript=self.format_history()
        )
        
        report_content = self.gemini_service.generate_feedback(prompt_text)
        
        # Save the report
        saved_path = self.report_service.save_report(self.role, report_content)
        return saved_path
