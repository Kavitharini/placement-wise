import os
import json
import time
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def analyze_resume(resume_text, company, job_description):

    prompt = f"""
You are an AI Placement Coach.

Analyze the resume according to the Job Description.

Return ONLY valid JSON.

{{
    "ats_score":0,
    "resume_summary":"",
    "strengths":[],
    "weaknesses":[],
    "missing_skills":[],
    "placement_risk":"",
    "risk_reason":"",
    "technical_questions":[],
    "hr_questions":[],
    "roadmap":["","","",""],
    "linkedin_summary":""
}}

Company:
{company}

Job Description:
{job_description}

Resume:
{resume_text}
"""

    # Retry Gemini up to 3 times
    for attempt in range(3):
        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            text = response.text.strip()

            if text.startswith("```json"):
                text = text.replace("```json", "").replace("```", "").strip()

            return json.loads(text)

        except Exception as e:

            print(f"Gemini Error (Attempt {attempt+1}):", e)

            if attempt < 2:
                time.sleep(5)
            else:
                # Fallback response so frontend never crashes
                return {
                    "ats_score": 0,
                    "resume_summary": "Gemini AI is temporarily unavailable. Please try again in a few minutes.",
                    "strengths": [],
                    "weaknesses": [],
                    "missing_skills": [],
                    "placement_risk": "Unknown",
                    "risk_reason": str(e),
                    "technical_questions": [],
                    "hr_questions": [],
                    "roadmap": [
                        "Retry the analysis after a few minutes."
                    ],
                    "linkedin_summary": ""
                }