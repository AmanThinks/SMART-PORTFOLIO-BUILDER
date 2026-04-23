def validate_content(content, analysis):
    errors = []
    score = 100

    # -------- 1. Required Sections --------
    required_sections = analysis.get("required_sections", [])

    for section in required_sections:
        if section.lower() not in content:
            errors.append(f"{section} section missing")
            score -= 10

    # -------- 2. Tone Check --------
    tone = analysis.get("tone")

    if tone == "Beginner":
        if len(content.get("about", {}).get("description", "")) < 50:
            errors.append("About section too short for beginner")
            score -= 5

    elif tone == "Professional":
        if len(content.get("experience", "")) < 80:
            errors.append("Experience section not detailed enough")
            score -= 5

    # -------- 3. Word Count Check --------
    total_length = len(str(content))

    if total_length < 200:
        errors.append("Overall content too short")
        score -= 10

    # -------- 4. Final Result --------
    return {
        "is_valid": len(errors) == 0,
        "score": score,
        "errors": errors
    }