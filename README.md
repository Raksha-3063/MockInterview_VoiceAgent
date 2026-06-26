# InterviewVoice AI (Version 1)

An AI-powered Mock Interview Assistant running in the terminal. It uses Google Gemini to conduct realistic technical interviews.

## Features
- Choose between Data Scientist, Data Analyst, and Software Engineer roles.
- Dynamic follow-up questions based on your answers.
- Exactly 5 questions per interview.
- Generates a final report with Strengths, Weaknesses, and Suggestions.

## Prerequisites
- Python 3.10+
- A Google Gemini API key

## Setup
1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
2. Activate the virtual environment:
   - Windows: `.\venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Add your API key to `.env`:
   - Open the `.env` file.
   - Replace `your_gemini_api_key_here` with your actual key.

## Usage
Run the application using:
```bash
python main.py
```

## Project Architecture
- `main.py`: The application entry point and terminal UI.
- `services/`: Contains the core logic for the interview flow and Gemini API connection.
- `prompts/`: Contains the text instructions that tell Gemini how to act.
- `reports/`: Where your final interview feedback will be saved.
