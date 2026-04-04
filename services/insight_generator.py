from typing import Dict, List


def generate_resume_insights(ats_result: Dict, score_result: Dict) -> Dict:
    issues = []
    suggestions = []
    strengths = []

    # -------------------------
    # Issues (Problems)
    # -------------------------
    for section in ats_result.get("missing_sections", []):
        issues.append(f"Missing important section: {section.capitalize()}.")

    if ats_result.get("missing_keywords"):
        issues.append(
            f"Missing important keywords: {', '.join(ats_result['missing_keywords'][:5])}."
        )

    if ats_result.get("achievement_issues"):
        issues.extend(ats_result["achievement_issues"])

    if ats_result.get("action_verb_issues"):
        issues.extend(ats_result["action_verb_issues"])

    if ats_result.get("formatting_issues"):
        issues.extend(ats_result["formatting_issues"])

    # -------------------------
    # Suggestions (Fixes)
    # -------------------------
    if ats_result.get("missing_keywords"):
        suggestions.append("Add missing keywords from the job description naturally into your resume.")

    if ats_result.get("missing_sections"):
        suggestions.append("Include all essential sections like Skills, Experience, and Education.")

    suggestions.append("Use strong action verbs like 'Developed', 'Built', 'Optimized'.")
    suggestions.append("Add measurable results (e.g., improved performance by 30%).")

    # -------------------------
    # Strengths (Based on Score)
    # -------------------------
    if score_result["jd_match_score"] > 70:
        strengths.append("Your resume aligns well with the job description.")

    if score_result["skill_match_score"] > 70:
        strengths.append("Your skills are relevant to the job role.")

    if score_result["ats_compatibility_score"] > 70:
        strengths.append("Your resume is fairly ATS-friendly.")

    # -------------------------
    return {
        "issues": issues,
        "suggestions": suggestions,
        "strengths": strengths
    }