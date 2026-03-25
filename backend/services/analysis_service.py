def analyze_profile(profile):

    # Safely extract values from dictionary
    skills = str(profile.get("skills", "")).lower()
    experience = str(profile.get("experience_level", "")).lower()

    # -------- Career Type Detection --------
    if "react" in skills or "javascript" in skills or "frontend" in skills:
        career_type = "Web Developer"

    elif "python" in skills or "fastapi" in skills or "backend" in skills:
        career_type = "Backend Developer"

    elif "cyber" in skills or "security" in skills or "penetration" in skills:
        career_type = "Cybersecurity"

    elif "machine learning" in skills or "ai" in skills or "data" in skills:
        career_type = "AI / Data"

    else:
        career_type = "General Tech"


    # -------- Experience Level --------
    if "0" in experience or "fresher" in experience or "beginner" in experience:
        level = "Beginner"

    elif "1" in experience or "2" in experience:
        level = "Intermediate"

    else:
        level = "Advanced"


    # -------- Portfolio Type --------
    if career_type == "Web Developer":
        portfolio_type = "Project Showcase"

    elif career_type == "Cybersecurity":
        portfolio_type = "Security Case Studies"

    elif career_type == "AI / Data":
        portfolio_type = "Research / ML Projects"

    else:
        portfolio_type = "Technical Portfolio"


    # -------- Template Recommendation --------
    if career_type in ["Web Developer", "Backend Developer"]:
        template_name = "developer.html"

    elif career_type in ["Cybersecurity", "AI / Data"]:
        template_name = "corporate.html"

    elif level == "Beginner":
        template_name = "minimal.html"

    else:
        template_name = "developer.html"


    # -------- Required Sections --------
    required_sections = [
        "About",
        "Skills",
        "Projects",
        "Education",
        "Certifications"
    ]


    # -------- Tone --------
    if level == "Beginner":
        tone = "Learning-focused"

    elif level == "Intermediate":
        tone = "Professional"

    else:
        tone = "Expert"


    return {
        "level": level,
        "career_type": career_type,
        "portfolio_type": portfolio_type,
        "template_name": template_name,
        "required_sections": required_sections,
        "tone": tone
    }