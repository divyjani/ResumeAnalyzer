import json
from typing import Dict, List
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv


load_dotenv()

def build_rewrite_prompt(structured_resume, job_description, issues):

    prompt_template = PromptTemplate.from_template("""
    You are a professional AI Resume Rewriting Assistant.

    ## Objective
    Rewrite the given resume to align with the provided job description while improving clarity, impact, and ATS compatibility.

    ## Strict Rules
    - Do NOT add fake information (no new skills, projects, companies, or experience)
    - Only rephrase, restructure, and optimize existing content
    - Improve action verbs and readability
    - Ensure ATS-friendly formatting (clear sections, bullet points)
    - Add missing keywords ONLY if they are already implied in the input
    - Keep content concise and professional
    - Output MUST be valid JSON (no extra text, no explanation)

    ## Input Data

    ### Resume (Structured JSON)
    {structured_resume}

    ### Job Description
    {job_description}

    ### Issues Identified
    {issues}

    ## Output Format (STRICT JSON)

    Return ONLY this JSON structure:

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

    ## Important
    - Do NOT include any text before or after JSON
    - Ensure valid JSON formatting (no trailing commas, proper quotes)
    """)

    llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0
        )
    
    parser = JsonOutputParser()

    chain = prompt_template | llm | parser

    res = chain.invoke({
        "structured_resume": structured_resume,
        "job_description": job_description,
        "issues": issues
    })
    return res

# async def call_llm(prompt: str) -> Dict:

   
    
#     # chain = prompt | llm | parser

#     # res = chain.invoke()
#     print(res)

#     return res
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


async def rewrite_resume(structured_resume, job_description, issues):
    rewritten = build_rewrite_prompt(structured_resume, job_description, issues)
    # print(prompt,"PROMOPTY")
    # rewritten = await call_llm(prompt)
    print(rewritten,"RWRTN")
    return rewritten