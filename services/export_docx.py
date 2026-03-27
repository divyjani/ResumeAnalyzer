from docx import Document
from docx.shared import Pt
from typing import Dict


def add_bullet(document: Document, text: str):
    p = document.add_paragraph(style="List Bullet")
    run = p.add_run(text)
    run.font.size = Pt(10.5)


def export_resume_to_docx(resume: Dict, output_path: str):
    doc = Document()

    # Title
    name = resume.get("full_name", "Unnamed Candidate")
    headline = resume.get("headline", "")

    title = doc.add_paragraph()
    title_run = title.add_run(name)
    title_run.bold = True
    title_run.font.size = Pt(16)

    if headline:
        sub = doc.add_paragraph()
        sub_run = sub.add_run(headline)
        sub_run.italic = True
        sub_run.font.size = Pt(11)

    # Summary
    summary = resume.get("summary", "")
    if summary:
        doc.add_heading("Summary", level=1)
        doc.add_paragraph(summary)

    # Skills
    skills = resume.get("skills", [])
    if skills:
        doc.add_heading("Skills", level=1)
        doc.add_paragraph(", ".join(skills))

    # Experience
    experience = resume.get("experience", [])
    if experience:
        doc.add_heading("Experience", level=1)
        for exp in experience:
            role = exp.get("role", "")
            company = exp.get("company", "")
            duration = exp.get("duration", "")

            p = doc.add_paragraph()
            r = p.add_run(f"{role} | {company} | {duration}")
            r.bold = True

            for desc in exp.get("description", []):
                add_bullet(doc, desc)

    # Projects
    projects = resume.get("projects", [])
    if projects:
        doc.add_heading("Projects", level=1)
        for project in projects:
            p = doc.add_paragraph()
            r = p.add_run(project.get("name", ""))
            r.bold = True
            desc = project.get("description", "")
            if desc:
                doc.add_paragraph(desc)
            tech = project.get("technologies", [])
            if tech:
                doc.add_paragraph("Technologies: " + ", ".join(tech))

    # Education
    education = resume.get("education", [])
    if education:
        doc.add_heading("Education", level=1)
        for edu in education:
            doc.add_paragraph(edu)

    # Certifications
    certifications = resume.get("certifications", [])
    if certifications:
        doc.add_heading("Certifications", level=1)
        for cert in certifications:
            doc.add_paragraph(cert)

    doc.save(output_path)