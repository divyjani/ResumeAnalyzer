from fastapi import APIRouter,UploadFile,File
# from services.task_services import upload_file

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from services.task_services import extract_resume_text
from services.task_services import structure_resume_text

router = APIRouter()


@router.post("/analyze-resume")
async def analyze_resume(job_title:str,
    resume_file: UploadFile = File(...),
    job_description: str = Form(...)
):
    # Basic file validation
    allowed_types = [
        "application/pdf",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "application/msword"
    ]

    if resume_file.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Only PDF/DOC/DOCX files are allowed.")

    # Step 1: Extract raw text
    raw_text = await extract_resume_text(resume_file)
    print("RAW\n DDD \n KKKK \n ",raw_text,"RRAAWWDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDYYYYYYYYYYYYYY")
    if not raw_text.strip():
        raise HTTPException(status_code=400, detail="Could not extract text from resume.")

    # Step 2: Structure the resume
    structured_data = await structure_resume_text(raw_text)
    print(structured_data,"ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss")
    return {
        "message": "Resume processed successfully",
        "job_title":job_title,
        "job_description": job_description,
        "structured_resume": structured_data
    }



# storing into vector db
# @router.post("/add_inputs")
# def add_inputs(Job_title: str, Job_description: str,upload_file:UploadFile=File):
#     result=upload_file(upload_file)
#     print("Inputs added successfully")
#     return {"message": "Inputs added successfully"}



