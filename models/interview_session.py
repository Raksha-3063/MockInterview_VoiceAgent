from dataclasses import dataclass
from typing import Optional

@dataclass
class InterviewSession:
    candidate_name: str
    role: str
    date_time: str
    resume_uploaded: bool
    resume_text: Optional[str] = None
