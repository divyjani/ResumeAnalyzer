from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from typing import Dict


def export_resume_to_pdf(resume: Dict, output_path: str):
    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    x = 1 * inch
    y = height - 1 * inch

    def write_line(text, bold=False, size=11, gap=14):
        nonlocal y
        if y < 1 * inch:
            c.showPage()
            y = height - 1 * inch

        if bold:
            c.setFont("Helvetica-Bold", size)
        else:
            c.setFont("Helvetica", size)

        c.drawString(x, y, text[:110])
        y -= gap

    name = resume.get("full_name", "Unnamed Candidate")
    headline = resume.get("headline", "")

    write_line(name, bold=True, size=16, gap=20)
    if headline:
        write_line(headline, size=11, gap=18)

    summary = resume.get("summary", "")
    if summary:
        write_line("Summary", bold=True, size=12, gap=16)
        write_line(summary, size=10, gap=14)

    skills = resume.get("skills", [])
    if skills:
        write_line("Skills", bold=True, size=12, gap=16)
        write_line(", ".join(skills), size=10, gap=14)

    experience = resume.get("experience", [])
    if experience:
        write_line("Experience", bold=True, size=12, gap=16)
        for exp in experience:
            write_line(f"{exp.get('role', '')} | {exp.get('company', '')} | {exp.get('duration', '')}", bold=True, size=10, gap=14)
            for desc in exp.get("description", []):
                write_line(f"- {desc}", size=10, gap=13)

    projects = resume.get("projects", [])
    if projects:
        write_line("Projects", bold=True, size=12, gap=16)
        for project in projects:
            write_line(project.get("name", ""), bold=True, size=10, gap=14)
            write_line(project.get("description", ""), size=10, gap=13)

    education = resume.get("education", [])
    if education:
        write_line("Education", bold=True, size=12, gap=16)
        for edu in education:
            write_line(edu, size=10, gap=13)

    certifications = resume.get("certifications", [])
    if certifications:
        write_line("Certifications", bold=True, size=12, gap=16)
        for cert in certifications:
            write_line(cert, size=10, gap=13)

    c.save()