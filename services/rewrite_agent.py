import json
from typing import Dict, List
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv


load_dotenv()

def build_rewrite_prompt(structured_resume: Dict, job_description: str, issues: Dict) -> str:
    return f"""
You are an expert resume rewriting assistant.

Your job:
- Rewrite the resume to better match the job description
- Improve wording, clarity, and ATS friendliness
- Use strong action verbs
- Keep the resume truthful
- DO NOT invent experience, skills, degrees, companies, or projects
- Only use information that already exists in the input
- You may reorder, rephrase, and optimize content
- Add missing keywords only if they are already supported by the input
- Return only valid JSON

Input resume JSON:
{json.dumps(structured_resume, indent=2)}

Job description:
{job_description}

Issues found:
{json.dumps(issues, indent=2)}

Return JSON in this format:
{{
  "full_name": "",
  "headline": "",
  "summary": "",
  "skills": [],
  "experience": [
    {{
      "company": "",
      "role": "",
      "duration": "",
      "description": []
    }}
  ],
  "projects": [
    {{
      "name": "",
      "description": "",
      "technologies": []
    }}
  ],
  "education": [],
  "certifications": [],
  "ats_notes": [],
  "rewrite_notes": []
}}
"""


async def call_llm(prompt: str) -> Dict:

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0
    )

    parser = JsonOutputParser()
    
    chain = prompt | llm | parser

    res = chain.invoke()
    print(res)

    return res
    # """
    # Replace this with Gemini / OpenAI / Anthropic / local model call.
    # This function must return a Python dict.
    # """
    # # Mock output for now
    # return {
    #     "full_name": "Rahul Sharma",
    #     "headline": "Backend Developer | Python | FastAPI | PostgreSQL",
    #     "summary": "Backend developer with experience in building REST APIs, working with databases, and improving backend performance.",
    #     "skills": ["Python", "FastAPI", "PostgreSQL", "Git", "REST APIs"],
    #     "experience": [
    #         {
    #             "company": "ABC Tech",
    #             "role": "Backend Developer Intern",
    #             "duration": "2024",
    #             "description": [
    #                 "Built REST APIs using FastAPI for internal application workflows.",
    #                 "Worked with PostgreSQL queries to support backend data operations.",
    #                 "Debugged backend issues and improved code maintainability."
    #             ]
    #         }
    #     ],
    #     "projects": [
    #         {
    #             "name": "Resume Analyzer",
    #             "description": "Built a GenAI-based resume analysis system for ATS checks and scoring.",
    #             "technologies": ["Python", "FastAPI", "LLM"]
    #         }
    #     ],
    #     "education": ["B.Tech in Computer Engineering"],
    #     "certifications": [],
    #     "ats_notes": [
    #         "Use simple headings for ATS compatibility.",
    #         "Keep bullets concise and results-focused."
    #     ],
    #     "rewrite_notes": [
    #         "Improved bullet structure and keyword alignment.",
    #         "Kept content truthful and ATS-friendly."
    #     ]
    # }


async def rewrite_resume(structured_resume: Dict, job_description: str, issues: Dict) -> Dict:
    prompt = build_rewrite_prompt(structured_resume, job_description, issues)
    rewritten = await call_llm(prompt)

    return rewritten