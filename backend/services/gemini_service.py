import os
import sys
from google import genai
from google.genai import errors

class GeminiService:
    def __init__(self):
        # The genai.Client automatically picks up the GEMINI_API_KEY from the environment
        try:
            self.client = genai.Client()
        except Exception as e:
            print(f"ERROR: Failed to initialize Gemini Client. Ensure GEMINI_API_KEY is properly configured. Details: {e}")
            sys.exit(1)
            
        # We use gemini-2.5-flash as the fast, cost-effective reasoning engine for text
        self.model_name = "gemini-2.5-flash"

    def _safe_generate_content(self, prompt_text: str, fallback_message: str) -> str:
        """
        Helper method to wrap API calls with try/except error handling.
        """
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt_text,
            )
            return response.text.strip()
        except Exception as e:
            # Catching generic Exception to handle both genai.errors.APIError and network issues
            print(f"\n[Service Error] Gemini encountered an issue: {e}")
            return fallback_message

    def generate_first_question(self, prompt_text: str) -> str:
        """
        Generates the first question of the interview.
        """
        return self._safe_generate_content(
            prompt_text,
            "We are currently experiencing technical difficulties. Could you tell me a little bit about your background instead?"
        )

    def generate_next_response(self, prompt_text: str) -> str:
        """
        Evaluates the user's answer and generates the next follow-up question.
        """
        return self._safe_generate_content(
            prompt_text,
            "That's an interesting point. Could you elaborate a bit more on your experience with related technologies?"
        )

    def generate_feedback(self, prompt_text: str) -> str:
        """
        Generates the final strengths, weaknesses, and suggestions report.
        """
        return self._safe_generate_content(
            prompt_text,
            "## Feedback Report\n\nUnfortunately, the AI encountered a network error while generating your full feedback report. However, your responses have been noted. Keep practicing and exploring!"
        )
