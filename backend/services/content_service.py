# services/content_service.py

from services.ai_service import generate_ai_content


def split_items(value):
    raw = str(value or "").replace("\n", ",")
    return [item.strip() for item in raw.split(",") if item.strip()]


def generate_content(profile, analysis):
    role = analysis.get("career_type", "")
    target_role = profile.get("target_role", role)
    skills_list = split_items(profile.get("skills", ""))
    experience_tools = split_items(profile.get("experience_tools", ""))
    project_tech = split_items(profile.get("project_tech", ""))
    project_features = split_items(profile.get("project_features", ""))

    web_keywords = (
        "web applications, frontend development, backend development, REST APIs, "
        "responsive design, UI/UX, scalable systems, clean code"
    )
    data_keywords = (
        "data analysis, data visualization, dashboards, statistical analysis, "
        "Python, SQL, Excel, Power BI"
    )
    cyber_keywords = (
        "cybersecurity, network security, vulnerability assessment, penetration testing, "
        "threat detection, risk management"
    )

    if role == "Web Developer":
        keywords = web_keywords
        base_home = (
            "A passionate Web Developer focused on building responsive and user-friendly web applications.\n"
            "Skilled in modern frontend and backend technologies, I create seamless digital experiences.\n"
            "Dedicated to writing clean, efficient code and delivering high-quality solutions."
        )
        base_about = (
            "I am a Web Developer with a strong focus on building responsive, scalable, and user-friendly web applications.\n"
            "I specialize in frontend and backend development, creating efficient and production-ready solutions.\n"
            "I continuously explore modern technologies and enjoy building meaningful digital experiences."
        )
    elif role == "Data Analyst":
        keywords = data_keywords
        base_home = (
            "A data-driven thinker passionate about turning complex data into actionable insights.\n"
            "Proficient in data analysis, visualization, and statistical techniques to solve real-world problems.\n"
            "Committed to delivering impactful, insight-driven solutions."
        )
        base_about = (
            "I am a data analysis enthusiast focused on transforming raw data into meaningful insights.\n"
            "I work on data cleaning, analysis, and visualization to solve real-world problems.\n"
            "I am committed to delivering clear, data-driven decisions and continuously improving my skills."
        )
    elif role == "Cybersecurity Analyst":
        keywords = cyber_keywords
        base_home = (
            "A passionate Cyber Security enthusiast focused on identifying vulnerabilities and securing digital systems.\n"
            "Skilled in ethical hacking, network security, and threat analysis.\n"
            "Dedicated to protecting applications and infrastructure from modern cyber threats."
        )
        base_about = (
            "I am passionate about cybersecurity and protecting systems, networks, and sensitive data from evolving threats.\n"
            "My interests include ethical hacking, vulnerability assessment, and penetration testing.\n"
            "I continuously learn new tools and techniques to build secure systems and prevent cyber threats."
        )
    else:
        keywords = ""
        base_home = f"{target_role} passionate about building impactful digital solutions."
        base_about = f"I am a {target_role} focused on continuous learning and building impactful solutions."

    prompt_home = f"""
Rewrite this portfolio introduction professionally.

Base Content:
{base_home}

Role: {target_role}
Skills: {profile.get('skills')}
Keywords: {keywords}

Make it:
- 2-3 lines
- Professional and impactful
- Use keywords naturally
"""

    prompt_about = f"""
Rewrite this About Me section professionally.

Base Content:
{base_about}

Role: {target_role}
Skills: {profile.get('skills')}
Education: {profile.get('degree')} from {profile.get('college_name')}
Keywords: {keywords}

Make it:
- 4-5 lines
- Professional and engaging
"""

    base_experience = f"""
Worked as a {profile.get('experience_role')} at {profile.get('experience_company')} where I was responsible for {profile.get('experience_tasks')}.
During this experience, I applied my knowledge of {profile.get('experience_tools')} to solve practical problems and improve outcomes.
I followed structured approaches and best practices to ensure efficient and reliable results.
This experience helped strengthen my domain knowledge and problem-solving skills.
"""

    prompt_experience = f"""
Rewrite this experience professionally.

Base Content:
{base_experience}

Role: {target_role}
Keywords: {keywords}

Make it:
- 3-4 lines
- Strong and professional
"""

    base_project = f"""
Developed {profile.get('project_name')} aimed at {profile.get('project_problem')}.
The solution was built using {profile.get('project_tech')}.
Key features include {profile.get('project_features')}.
This project demonstrates my ability to apply technical knowledge to solve real-world challenges.
"""

    prompt_project = f"""
Rewrite this project description professionally.

Base Content:
{base_project}

Role: {target_role}
Keywords: {keywords}

Make it:
- Clear and impactful
- Portfolio-ready
"""

    home_intro = generate_ai_content(prompt_home)
    about_text = generate_ai_content(prompt_about)
    experience_text = generate_ai_content(prompt_experience)
    project_text = generate_ai_content(prompt_project)

    content = {
        "home": {
            "name": profile.get("full_name"),
            "role": target_role,
            "intro": home_intro,
        },
        "about": {
            "description": about_text,
            "soft_skills": [
                "Leadership",
                "Creative Thinking",
                "Problem Solving",
                "Communication",
                "Continuous Learning",
            ],
        },
        "skills": skills_list,
        "tech_stack": skills_list,
        "experience": {
            "role": profile.get("experience_role"),
            "company": profile.get("experience_company"),
            "summary": experience_text,
            "tasks": split_items(profile.get("experience_tasks", "")),
            "tools": experience_tools,
        },
        "projects": [
            {
                "title": profile.get("project_name"),
                "problem": profile.get("project_problem"),
                "description": project_text,
                "tech_stack": project_tech,
                "features": project_features,
            }
        ],
        "education": {
            "degree": profile.get("degree"),
            "college_name": profile.get("college_name"),
            "passout_year": profile.get("passout_year"),
            "summary": (
                f"{profile.get('degree')} from {profile.get('college_name')} "
                f"({profile.get('passout_year')})"
            ),
        },
        "certifications": [],
        "contact": {
            "email": profile.get("email"),
            "linkedin": profile.get("linkedin_url"),
            "github": profile.get("github_url"),
            "location": profile.get("location"),
        },
    }

    if profile.get("cert_name"):
        content["certifications"] = [
            {
                "name": profile.get("cert_name"),
                "issuer": profile.get("cert_issuer"),
                "year": profile.get("cert_year"),
            }
        ]

    return content
