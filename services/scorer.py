import re
from typing import Dict, List
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s+]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def jd_resume_similarity(resume_text: str, job_description: str) -> float:
    """
    Returns similarity score between 0 and 1.
    """
    corpus = [normalize_text(resume_text), normalize_text(job_description)]
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf = vectorizer.fit_transform(corpus)
    similarity = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    return float(similarity)

def skill_match_score(structured_resume: Dict, job_description: str) -> float:
    """
    Measures overlap between resume skills and JD keywords.
    """
    resume_skills = [s.lower() for s in structured_resume.get("skills", [])]
    jd_text = normalize_text(job_description)

    matched = 0
    for skill in resume_skills:
        if skill in jd_text:
            matched += 1

    if len(resume_skills) == 0:
        return 0.0

    return matched / len(resume_skills)

def experience_match_score(structured_resume: Dict, job_description: str) -> float:
    """
    Very simple experience scoring:
    - checks if experience section exists
    - checks if role-related words appear in experience text
    """
    experiences = structured_resume.get("experience", [])
    if not experiences:
        return 0.0

    exp_text = " ".join([
        f"{item.get('role', '')} {item.get('description', '')}"
        for item in experiences
    ]).lower()

    jd_text = normalize_text(job_description)

    # overlap words
    jd_words = set(jd_text.split())
    exp_words = set(exp_text.split())

    overlap = len(jd_words.intersection(exp_words))
    return min(overlap / 20.0, 1.0)  # capped at 1.0

def ats_compatibility_score(ats_result: Dict) -> float:
    """
    Fewer issues = higher score.
    """
    issue_count = ats_result.get("overall_issues_count", 0)

    if issue_count == 0:
        return 1.0
    elif issue_count <= 2:
        return 0.85
    elif issue_count <= 5:
        return 0.65
    elif issue_count <= 8:
        return 0.40
    else:
        return 0.20

def clarity_impact_score(raw_resume_text: str) -> float:
    """
    Simple score based on strong verbs and measurable content.
    """
    text = normalize_text(raw_resume_text)

    action_verbs = [
        "built", "created", "developed", "designed", "implemented",
        "led", "improved", "optimized", "managed", "delivered",
        "reduced", "increased", "automated", "analyzed"
    ]

    verb_count = sum(1 for verb in action_verbs if verb in text)
    number_count = len(re.findall(r"\d+", text))

    score = 0.0
    score += min(verb_count / 5.0, 0.5)       # max 0.5
    score += min(number_count / 5.0, 0.5)     # max 0.5

    return min(score, 1.0)

def calculate_resume_score(
    structured_resume: Dict,
    raw_resume_text: str,
    job_description: str,
    ats_result: Dict
) -> Dict:
    """
    Final weighted score out of 100.
    """

    jd_match = jd_resume_similarity(raw_resume_text, job_description)          # 0 - 1
    skill_match = skill_match_score(structured_resume, job_description)        # 0 - 1
    exp_match = experience_match_score(structured_resume, job_description)     # 0 - 1
    ats_score = ats_compatibility_score(ats_result)                            # 0 - 1
    clarity_score = clarity_impact_score(raw_resume_text)                     # 0 - 1

    final_score = (
        jd_match * 30 +
        skill_match * 25 +
        exp_match * 20 +
        ats_score * 15 +
        clarity_score * 10
    )

    return {
        "jd_match_score": round(jd_match * 100, 2),
        "skill_match_score": round(skill_match * 100, 2),
        "experience_match_score": round(exp_match * 100, 2),
        "ats_compatibility_score": round(ats_score * 100, 2),
        "clarity_impact_score": round(clarity_score * 100, 2),
        "final_resume_score_out_of_100": round(final_score, 2)
    }