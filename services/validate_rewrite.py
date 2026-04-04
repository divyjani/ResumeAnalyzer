from typing import Dict

def validate_rewrite(original: Dict, rewritten: Dict) -> Dict:
    warnings = []

    original_skills = set(s.lower() for s in original.get("skills", []))
    rewritten_skills = set(s.lower() for s in rewritten.get("skills", []))

    # Check for suspicious new skills
    added_skills = rewritten_skills - original_skills
    if added_skills:
        warnings.append(
            f"New skills added in rewrite: {', '.join(added_skills)}. Verify they are truthful."
        )

    # Basic required fields
    required_fields = ["full_name", "summary", "skills", "experience", "education"]
    for field in required_fields:
        if field not in rewritten:
            warnings.append(f"Missing required field: {field}")

    return {
        "is_valid": len(warnings) == 0,
        "warnings": warnings
    }