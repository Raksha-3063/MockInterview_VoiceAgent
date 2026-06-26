import os
from pypdf import PdfReader

class ResumeParserService:
    def __init__(self):
        pass

    def extract_text(self, pdf_path: str) -> str:
        """
        Extracts all text from a given PDF resume.
        Returns the text string, or None if extraction fails.
        """
        if not pdf_path:
            return None
            
        if not os.path.exists(pdf_path):
            print(f"[ResumeParser Warning] File not found: {pdf_path}")
            return None

        try:
            reader = PdfReader(pdf_path)
            extracted_text = []
            
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    extracted_text.append(text)
                    
            full_text = "\n".join(extracted_text).strip()
            
            if not full_text:
                print("[ResumeParser Warning] No text could be extracted from the PDF.")
                return None
                
            return full_text
            
        except Exception as e:
            print(f"[ResumeParser Error] Failed to parse PDF: {e}")
            return None
