from pydantic import BaseModel, EmailStr
from typing import List, Optional,Dict


class ExperienceItem(BaseModel):
    company: Optional[str] = None
    role: Optional[str] = None
    duration: Optional[str] = None
    description: Optional[str] = None


class ProjectItem(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    technologies: Optional[List[str]] = []


class StructuredResume(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    skills: List[str] = []
    experience: List[ExperienceItem] = []
    projects: List[ProjectItem] = []
    education: List[str] = []
    certifications: List[str] = []


# Schema for Resume rewriting 
from pydantic import BaseModel
from typing import List

# class IssuesModel(BaseModel):
#     issues: List[str]
#     suggestions: List[str]
#     strengths: List[str]

class Project(BaseModel):
    name: str
    description: str
    tasks: List[str]

# class ResumeModel(BaseModel):
#     name: str
#     email: str
#     phone: str
#     linkedin: str
#     summary: str
#     projects: List[Project]

class RewriteRequest(BaseModel):
    structured_resume: Dict
    job_description: str
    issues: Dict