# services/analysis_service.py

def analyze_profile(profile):

    # -------- Extract Values --------
    skills = str(profile.get("skills", "")).lower()
    experience = str(profile.get("experience_level", "")).lower()
    target_role = str(profile.get("target_role", "")).lower()

    # -------- KEYWORD BANK (ADVANCED) --------

    web_keywords = [
        "web", "frontend", "html", "css", "javascript", "react", "angular", "vue",
        "ui", "ux", "bootstrap", "tailwind", "responsive", "web development"
    ]

    data_keywords = [
        "data", "analysis", "analyst", "python", "sql", "excel", "power bi", "tableau",
        "pandas", "numpy", "matplotlib", "seaborn", "statistics", "data visualization",
        "data science", "machine learning", "ml", "ai", "deep learning"
    ]

    cyber_keywords = [
        "cyber", "security", "penetration", "ethical hacking", "vulnerability",
        "network security", "kali", "nmap", "burp suite", "metasploit",
        "wireshark", "threat", "risk", "information security"
    ]

    # -------- Career Type Detection --------

    # PRIORITY: TARGET ROLE
    if any(word in target_role for word in cyber_keywords):
        career_type = "Cybersecurity Analyst"

    elif any(word in target_role for word in data_keywords):
        career_type = "Data Analyst"

    elif any(word in target_role for word in web_keywords):
        career_type = "Web Developer"

    else:
        # -------- FALLBACK TO SKILLS --------
        if any(word in skills for word in cyber_keywords):
            career_type = "Cybersecurity Analyst"

        elif any(word in skills for word in data_keywords):
            career_type = "Data Analyst"

        elif any(word in skills for word in web_keywords):
            career_type = "Web Developer"

        else:
            career_type = "Web Developer"  # default fallback

    # -------- Experience Level --------
    if any(word in experience for word in ["0", "fresher", "beginner"]):
        level = "Beginner"

    elif any(word in experience for word in ["1", "2"]):
        level = "Intermediate"

    else:
        level = "Advanced"

    # -------- Portfolio Type --------
    if career_type == "Web Developer":
        portfolio_type = "Project Showcase"

    elif career_type == "Data Analyst":
        portfolio_type = "Data Projects Portfolio"

    elif career_type == "Cybersecurity Analyst":
        portfolio_type = "Security Case Studies"

    else:
        portfolio_type = "Technical Portfolio"

    # -------- Template Selection --------
    template_name = "developer.html"

    # -------- Required Sections --------
    required_sections = [
        "About",
        "Skills",
        "Projects",
        "Experience",
        "Education",
        "Certifications",
        "Contact"
    ]

    # -------- Tone --------
    if level == "Beginner":
        tone = "Learning-focused"

    elif level == "Intermediate":
        tone = "Professional"

    else:
        tone = "Expert"

    # -------- FINAL OUTPUT --------
    return {
        "level": level,
        "career_type": career_type,
        "portfolio_type": portfolio_type,
        "template_name": template_name,
        "required_sections": required_sections,
        "tone": tone
    } 