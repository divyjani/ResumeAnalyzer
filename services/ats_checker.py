import re
from collections import Counter
from typing import List, Dict

# A simple list of common strong action verbs
ACTION_VERBS = {
    "built", "created", "developed", "designed", "implemented", "led",
    "improved", "optimized", "managed", "handled", "delivered",
    "achieved", "reduced", "increased", "automated", "analyzed"
}

# Sections expected in a professional resume
REQUIRED_SECTIONS = [
    "skills",
    "experience",
    "education"
]

def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s+]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def extract_keywords_from_jd(job_description: str, top_n: int = 10) -> List[str]:
    """
    Very simple keyword extractor.
    In production, you can replace this with:
    - TF-IDF
    - RAKE
    - spaCy noun chunks
    - LLM-based keyword extraction
    """
    jd = clean_text(job_description)
    words = jd.split()

    # remove very common words manually
    stop_words = {
        "and", "or", "the", "a", "an", "to", "for", "of", "in",
        "with", "on", "at", "by", "as", "is", "are", "be", "this",
        "that", "you", "your", "we", "our", "job", "role", "position"
    }

    filtered_words = [w for w in words if w not in stop_words and len(w) > 2]
    counts = Counter(filtered_words)

    return [word for word, _ in counts.most_common(top_n)]

def check_missing_sections(structured_resume: Dict) -> List[str]:
    missing = []
    for section in REQUIRED_SECTIONS:
        if not structured_resume.get(section):
            missing.append(section)
    return missing

def check_keyword_presence(resume_text: str, job_description: str) -> List[str]:
    resume_text = clean_text(resume_text)
    keywords = extract_keywords_from_jd(job_description, top_n=12)

    missing_keywords = []
    for kw in keywords:
        if kw not in resume_text:
            missing_keywords.append(kw)

    return missing_keywords

def check_action_verbs(resume_text: str) -> List[str]:
    """
    Checks whether resume bullet points contain strong action verbs.
    """
    text = clean_text(resume_text)
    words = set(text.split())

    found_verbs = words.intersection(ACTION_VERBS)
    if len(found_verbs) == 0:
        return ["No strong action verbs found. Use words like built, developed, improved, led."]
    return []

def check_achievement_quality(resume_text: str) -> List[str]:
    """
    A good achievement usually has numbers, percentages, or impact words.
    """
    text = resume_text.lower()

    # simple pattern checks
    has_numbers = bool(re.search(r"\d", text))
    has_percent = "%" in text
    has_impact_words = any(word in text for word in ["improved", "increased", "reduced", "saved", "optimized"])

    if not (has_numbers or has_percent or has_impact_words):
        return ["Resume bullets do not show measurable impact. Add numbers, percentages, or results."]
    return []

def check_basic_formatting(resume_text: str) -> List[str]:
    """
    Very simple ATS formatting checks.
    """
    issues = []
    text = resume_text.lower()

    if "table" in text:
        issues.append("Avoid tables because many ATS systems cannot read them properly.")

    if "image" in text or "photo" in text:
        issues.append("Avoid images or profile photos in ATS resumes.")

    if len(resume_text.splitlines()) < 10:
        issues.append("Resume looks too short or badly formatted.")

    return issues

def ats_quality_check(structured_resume: Dict, raw_resume_text: str, job_description: str) -> Dict:
    missing_sections = check_missing_sections(structured_resume)
    missing_keywords = check_keyword_presence(raw_resume_text, job_description)
    action_verb_issues = check_action_verbs(raw_resume_text)
    achievement_issues = check_achievement_quality(raw_resume_text)
    formatting_issues = check_basic_formatting(raw_resume_text)

    spelling_grammar_note = (
        "Use a grammar/spell checker library like LanguageTool in production."
    )

    return {
        "missing_sections": missing_sections,
        "missing_keywords": missing_keywords,
        "action_verb_issues": action_verb_issues,
        "achievement_issues": achievement_issues,
        "formatting_issues": formatting_issues,
        # "spelling_grammar_note": spelling_grammar_note,
        "overall_issues_count": (
            len(missing_sections)
            + len(missing_keywords)
            + len(action_verb_issues)
            + len(achievement_issues)
            + len(formatting_issues)
        )
    }