from fastapi import APIRouter,UploadFile,File
# from services.task_services import upload_file
from schemas.resume_schema import RewriteRequest
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from services.task_services import extract_resume_text
from services.task_services import structure_resume_text
from services.ats_checker import ats_quality_check
from services.scorer import calculate_resume_score
from services.insight_generator import generate_resume_insights

from services.rewrite_agent import rewrite_resume
from services.validate_rewrite import validate_rewrite
from services.export_docx import export_resume_to_docx
from services.export_pdf import export_resume_to_pdf
from pydantic import BaseModel
from typing import Dict
import os
import uuid
from fastapi.responses import FileResponse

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
    # print("RAW\n DDD \n KKKK \n ",raw_text,"RRAAWWDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDYYYYYYYYYYYYYY")
    if not raw_text.strip():
        raise HTTPException(status_code=400, detail="Could not extract text from resume.")

    # Step 2: Structure the resume
    structured_data = await structure_resume_text(raw_text)
    # print(structured_data,"ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss")
    # return {
    #     "message": "Resume processed successfully",
    #     "job_title":job_title,
    #     "job_description": job_description,
    #     "structured_resume": structured_data
    # }
    ats_data= ats_quality_check(structured_data,raw_text,job_description)

    # print("ATS DATA _____________________________________________________________:",ats_data)

    resume_score = calculate_resume_score(structured_data,raw_text,job_description,ats_data)

    # print("RESUME _________________________________________ SCORE ++++++++++++++++++:",resume_score)

    issues=generate_resume_insights(ats_data, resume_score)
    print("HUMAN INSIGHTS -----------------------------------------------------------------",issues)

    return {
        "message": "Resume processed successfully",
        "job_title":job_title,
        "job_description": job_description,
        "structured_resume": structured_data,
        "ats_score":ats_data,
        "resume_score":resume_score,
        "human_insights":issues
    }



# storing into vector db
# @router.post("/add_inputs")
# def add_inputs(Job_title: str, Job_description: str,upload_file:UploadFile=File):
#     result=upload_file(upload_file)
#     print("Inputs added successfully")
#     return {"message": "Inputs added successfully"}

#---------------------------------------------------------------------------------------------------

# Now the variable defined is passed from the frontend ,as 
# we already passed data in /analyze-resume route 



@router.post("/rewrite-resume")
async def rewrite_resume_endpoint(req: RewriteRequest):
    print(req)
    
    rewritten = await rewrite_resume(
        structured_resume=req.structured_resume,
        job_description=req.job_description,
        issues=req.issues
    )

    validation = validate_rewrite(req.structured_resume, rewritten)

    return {
        "message":"Success",
        "rewritten_resume": rewritten,
        # "validation": validation
    }


@router.post("/download-resume")
async def download_resume(req: RewriteRequest, file_format: str = "docx"):
    rewritten = await rewrite_resume(
        structured_resume=req.structured_resume,
        job_description=req.job_description,
        issues=req.issues
    )

    # validation = validate_rewrite(req.structured_resume, rewritten)
    # if not validation["is_valid"]:
    #     raise HTTPException(status_code=400, detail=validation["warnings"])

    os.makedirs("exports", exist_ok=True)
    file_id = str(uuid.uuid4())

    if file_format.lower() == "docx":
        output_path = f"exports/{file_id}.docx"
        export_resume_to_docx(rewritten, output_path)
        return FileResponse(
            path=output_path,
            filename="rewritten_resume.docx",
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

    elif file_format.lower() == "pdf":
        output_path = f"exports/{file_id}.pdf"
        export_resume_to_pdf(rewritten, output_path)
        return FileResponse(
            path=output_path,
            filename="rewritten_resume.pdf",
            media_type="application/pdf"
        )

    else:
        raise HTTPException(status_code=400, detail="Unsupported file format. Use docx or pdf.")