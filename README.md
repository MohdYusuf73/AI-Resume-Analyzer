# AI Resume Analyzer

An AI-powered Resume Analyzer built using Python and Google's Gemini API. The application analyzes a resume and generates a concise ATS-style report with a resume summary, ATS score, strengths, areas for improvement, missing skills, suggested projects, interview readiness, and a final verdict.

---

## Features

- AI-powered resume analysis using Google Gemini
- Generates an ATS-style resume evaluation
- Resume summary generation
- ATS score estimation
- Identifies strengths and weaknesses
- Suggests missing technical skills
- Recommends relevant projects
- Provides interview readiness feedback
- Simple terminal-based interface

---

## Tech Stack

- Python
- Google Gemini API
- Google GenAI SDK
- python-dotenv

---

## Project Structure

```
AI-Resume-Analyzer/
│── resume_analyzer.py
│── requirements.txt
│── README.md
│── .gitignore
│── .env                 # Not uploaded to GitHub
└── images/
    └── output.png
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/MohdYusuf73/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a `.env` File

Create a file named `.env` inside the project folder and add:

```env
OPENAI_API_KEY=YOUR_API_KEY
```

Replace `YOUR_API_KEY` with your Gemini API key.

### 4. Run the Application

```bash
python resume_analyzer.py
```

---

## Usage

1. Run the application.
2. Enter the full path of your resume.
3. Wait for the AI to analyze the resume.
4. View the generated report.
5. Type `exit` to close the application.

---

## Sample Output

```
==================================================
            AI RESUME ANALYSIS REPORT
==================================================

Resume Summary

ATS Score
Score: XX/100

Strengths

Areas for Improvement

Missing Skills

Suggested Projects

Interview Readiness

Final Verdict

==================================================
```

---

## Demo

Below is an example of the generated resume analysis report.

![AI Resume Analyzer Output](images/output.png)

---

## Future Improvements

- Web-based interface
- Resume and Job Description Matching
- PDF Report Export
- Resume Comparison
- Authentication System
- Resume History Dashboard

---

## Skills Demonstrated

- Python Programming
- Prompt Engineering
- Google Gemini API Integration
- Environment Variable Management
- File Handling
- API Integration
- Git & GitHub

---

## License

This project is intended for learning and portfolio purposes.

---

## Author

**Mohd Yusuf**

Computer Science Student | AI Enthusiast