import os
from datetime import datetime

class ReportService:
    def __init__(self, reports_dir: str = "reports"):
        self.reports_dir = reports_dir
        if not os.path.exists(self.reports_dir):
            os.makedirs(self.reports_dir)

    def save_report(self, role: str, content: str) -> str:
        """
        Saves the generated feedback content to a markdown file in the reports directory.
        Returns the path to the saved file.
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_role = role.replace(" ", "_").lower()
        filename = f"{safe_role}_feedback_{timestamp}.md"
        filepath = os.path.join(self.reports_dir, filename)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        return filepath
