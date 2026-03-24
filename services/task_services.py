

# def upload_file(file):
#     return {"message": "File uploaded successfully"}


import os
import tempfile
from fastapi import UploadFile
from docx import Document
from pypdf import PdfReader
import pytesseract
from pdf2image import convert_from_path

#Extract Text from resume as from files docx ,pdf etc
async def extract_resume_text(file: UploadFile) -> str:
    filename = file.filename.lower()

    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(filename)[1]) as temp_file:
        content = await file.read()
        temp_file.write(content)
        temp_path = temp_file.name

    try:
        if filename.endswith(".docx"):
            return extract_text_from_docx(temp_path)

        elif filename.endswith(".pdf"):
            text = extract_text_from_pdf(temp_path)

            # If PDF has very little text, treat it like scanned PDF and use OCR
            if len(text.strip()) < 50:
                text = extract_text_from_scanned_pdf(temp_path)

            return clean_text(text)

        elif filename.endswith(".doc"):
            # In production, convert .doc to .docx or PDF first
            raise ValueError("DOC files should be converted to DOCX or PDF before processing.")

        else:
            raise ValueError("Unsupported file type.")
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


def extract_text_from_docx(file_path: str) -> str:
    doc = Document(file_path)
    paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
    return "\n".join(paragraphs)


def extract_text_from_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


def extract_text_from_scanned_pdf(file_path: str) -> str:
    images = convert_from_path(file_path)
    text = ""

    for image in images:
        text += pytesseract.image_to_string(image) + "\n"

    return text

def clean_text(text: str) -> str:
    # Basic normalization
    text = text.replace("\x00", " ")
    text = "\n".join(line.strip() for line in text.splitlines())
    text = "\n".join(line for line in text.splitlines() if line)
    return text.strip()

# -------------------------------------------------------------------------------------------
# -----------------------------------------------------------------------------------------------
# Text Extraction is OVerrrrrrR

# ----------------------------------------------------------------
# Conversion into structured Output

import json
from schemas.resume_schema import StructuredResume
from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os 


load_dotenv()

async def structure_resume_text(raw_text: str) -> dict:

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0
    )

    parser = JsonOutputParser()

    prompt = PromptTemplate(
        template="""
You are an advanced resume parser.

Extract structured data from the resume.

{format_instructions}

Resume Text:
{text}
""",
        input_variables=["text"],
        partial_variables={
            "format_instructions": parser.get_format_instructions()
        }
    )

    chain = prompt | llm | parser

    res = chain.invoke({"text": raw_text})

    return res


# # ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
# #Converting pdf into a structured format 

# import json
# from schemas.resume_schema import StructuredResume
# from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
# from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
# from langchain_groq import ChatGroq
# from dotenv import load_dotenv
# import os 


# load_dotenv()

# async def structure_resume_text(raw_text: str) -> dict:
#     """
#     In production, this function will call your GenAI model
#     and ask it to return structured JSON.
#     """

#     llm = ChatGroq(
#     model="llama3-70b-8192",  # best model
#     temperature=0
# )
#     # struct_llm=llm.with_structured_output(StructuredResume)
#     parser=PydanticOutputParser(pydantic_object=StructuredResume)
#     format_instructions=parser.get_format_instructions()
#     format_instructions = format_instructions.replace("{", "{{").replace("}", "}}")
#     prompt=few_shot_prompting(format_instructions)

#     # prompt = PromptTemplate.from_template(input_variables={text:raw_text},template="""
#     # You are a resume parsing engine.
#     # Extract the following from the resume text and return ONLY valid JSON:
#     # - full_name
#     # - email
#     # - phone
#     # - skills
#     # - experience
#     # - projects
#     # - education
#     # - certifications

#     # Resume text:
#     # {raw_text}
#     # """)

#     chain=prompt|llm|parser
#     res=chain.invoke({"text":raw_text})
#     return res

# def few_shot_prompting(format_instructions):
#     example_prompt = PromptTemplate.from_template(
#         """Resume Text:
# {text}

# Output:
# {output}
# """
#     )

#     examples = [
#         {
#             "text": "John Doe\njohn.doe@gmail.com\nSkills: Python",
#             "output": """{
# "full_name": "John Doe",
# "email": "john.doe@gmail.com",
# "phone": "",
# "skills": ["Python"],
# "experience": [],
# "projects": [],
# "education": [],
# "certifications": []
# }"""
#         }
#     ]

#     few_shot_prompt = FewShotPromptTemplate(
#         examples=examples,
#         example_prompt=example_prompt,
#         prefix=f"""
# You are an advanced resume parser.

# Return ONLY valid JSON.

# {format_instructions}
# """,
#         suffix="""
# Resume Text:
# {text}

# Output:
# """,
#         input_variables=["text"]
#     )

#     return few_shot_prompt
    # print("helloooooooooooooooooooooooooooooooooooooooooooooo",output,"hiiiiiiiiiiiihiiiiiiiiiyjjjjjjjjjjjjjjjjjjjjjjjjjjjjjhhhhhhhhhhhhhjj")
    # example_prompt = PromptTemplate.from_template(
    # """Resume Text:
    # {text}

    # Output:
    # {output}
    # """
    # )

    # examples = [
    # {
    #         "text": """John Doe
    # john.doe@gmail.com | +1-1234567890

    # Skills: Python, Java, SQL

    # Experience:
    # Software Engineer at XYZ Corp (2021-2023)
    # Worked on backend APIs.

    # Education:
    # B.Tech in Computer Science

    # Projects:
    # E-commerce API using Django

    # Certifications:
    # AWS Certified Developer""",

    #         "output": """{
    #     "full_name": "John Doe",
    #     "email": "john.doe@gmail.com",
    #     "phone": "+1-1234567890",
    #     "skills": ["Python", "Java", "SQL"],
    #     "experience": [
    #         {
    #             "company": "XYZ Corp",
    #             "role": "Software Engineer",
    #             "duration": "2021-2023",
    #             "description": "Worked on backend APIs."
    #         }
    #     ],
    #     "projects": [
    #         {
    #             "name": "E-commerce API",
    #             "description": "Built using Django",
    #             "technologies": ["Django"]
    #         }
    #     ],
    #     "education": ["B.Tech in Computer Science"],
    #     "certifications": ["AWS Certified Developer"]
    # }"""
    #     },

    #     {
    #         "text": """Divya Sharma
    # Email: divya.sharma@gmail.com

    # Skills: React, Node.js

    # Education:
    # MCA

    # Projects:
    # Chat App using MERN stack""",

    #         "output": """{
    #     "full_name": "Divya Sharma",
    #     "email": "divya.sharma@gmail.com",
    #     "phone": "",
    #     "skills": ["React", "Node.js"],
    #     "experience": [],
    #     "projects": [
    #         {
    #             "name": "Chat App",
    #             "description": "Built using MERN stack",
    #             "technologies": ["MongoDB", "Express", "React", "Node.js"]
    #         }
    #     ],
    #     "education": ["MCA"],
    #     "certifications": []
    # }"""
    #     }
    # ]


    # few_shot_prompt = FewShotPromptTemplate(
    #     examples=examples,
    #     example_prompt=example_prompt,
    #     prefix="""
    # You are an advanced resume parsing engine.

    # Extract structured information from resume text and
    #  return ONLY valid JSON in this format
    #  ;{output}

    # Rules:
    # - Do NOT return anything except JSON
    # - If a field is missing, return empty string "" or empty list []
    # - Extract clean and structured data
    # - Skills must be a list
    # - Experience must include company, role, duration, description
    # - Projects must include name, description, technologies
    # """,
    #     suffix="""
    # Resume Text:
    # {text}

    # Output:
    # """,
    #     input_variables=["text"]
    # )
    # return few_shot_prompt