from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("OPENAI_API_KEY")) 


while True:
    filepath = input("Enter resume path: ")

    if filepath == "exit":
        break

    if(os.path.isfile(filepath)):
        uploaded_file = client.files.upload(file=filepath)
        response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            """
            You are an experienced Software Engineering recruiter.

            Analyze the uploaded resume and generate a concise, professional report.

            Rules:
            - Keep the total response under 300 words.
            - Be direct and practical.
            - Do NOT use Markdown symbols such as #, ##, ** or backticks.
            - Use simple headings.
            - Use short bullet points.
            - Do not repeat information.
            - Suggest only realistic improvements.

            Return ONLY in the following format:

            ==================================================
                    AI RESUME ANALYSIS REPORT
            ==================================================

            Resume Summary
            Write 2 concise lines summarizing the candidate.

            ATS Score
            Score: XX/100
            Reason: One sentence only.

            Strengths
            • Point 1
            • Point 2
            • Point 3

            Areas for Improvement
            • Point 1
            • Point 2
            • Point 3

            Missing Skills
            • Skill 1
            • Skill 2
            • Skill 3

            Suggested Projects
            1. Project Name
            2. Project Name
            3. Project Name

            Interview Readiness
            Write only 2 concise sentences.

            Final Verdict
            Write only 2 concise sentences.

            ==================================================
                """,
        uploaded_file
    ]
        )
        print(response.text)

    else:
        print("file not found")

    
        

