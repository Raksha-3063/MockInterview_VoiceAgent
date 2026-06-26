import os
from datetime import datetime
from models.interview_session import InterviewSession

class ReportService:
    def __init__(self, reports_dir: str = "reports"):
        self.reports_dir = reports_dir
        if not os.path.exists(self.reports_dir):
            os.makedirs(self.reports_dir)

    def generate_professional_report(self, session: InterviewSession, llm_evaluation: dict, transcript: str, facts: list) -> str:
        """
        Builds a comprehensive, 13-section Markdown document from structured data.
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_role = session.role.replace(" ", "_").lower()
        filename = f"{safe_role}_{session.candidate_name.replace(' ', '_').lower()}_{timestamp}.md"
        filepath = os.path.join(self.reports_dir, filename)

        def format_list(items):
            if not items:
                return "None provided."
            return "\n".join(f"- {item}" for item in items)

        report_md = f"""# Professional Interview Analytics Report

## 1. Interview Information
- **Candidate Name:** {session.candidate_name}
- **Interview Role:** {session.role}
- **Date & Time:** {session.date_time}
- **Resume Uploaded:** {"Yes" if session.resume_uploaded else "No"}

## 2. Candidate Summary
{llm_evaluation.get("candidate_summary", "N/A")}

## 3. Resume Highlights
{llm_evaluation.get("resume_highlights", "No resume provided or analyzed.")}

## 4. Overall Interview Score
**{llm_evaluation.get("overall_score", "N/A")} / 100**

## 5. Category-wise Scores
- **Technical Knowledge:** {llm_evaluation.get("technical_score", "N/A")}/100
- **Communication:** {llm_evaluation.get("communication_score", "N/A")}/100
- **Confidence:** {llm_evaluation.get("confidence_score", "N/A")}/100
- **Problem Solving:** {llm_evaluation.get("problem_solving_score", "N/A")}/100

## 6. Technical Evaluation
{llm_evaluation.get("technical_evaluation", "N/A")}

## 7. Strengths
{format_list(llm_evaluation.get("strengths", []))}

## 8. Weaknesses
{format_list(llm_evaluation.get("weaknesses", []))}

## 9. Personalized Learning Roadmap
{format_list(llm_evaluation.get("learning_roadmap", []))}

## 10. Recommended Topics and Resources
{format_list(llm_evaluation.get("recommended_topics", []))}

## 11. Final Hiring Recommendation
**{llm_evaluation.get("hiring_recommendation", "Pending Review")}**

## 12. Conversation Memory (Extracted Facts)
{format_list(facts) if facts else "No facts were extracted."}

## 13. Complete Interview Transcript
{transcript}
"""
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(report_md)

        return filepath
