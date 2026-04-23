from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
from database import get_db
from models.user_profile import UserProfile

from services.analysis_service import analyze_profile
from services.content_service import generate_content
from services.template_service import save_generated_portfolio
from services.validation_service import validate_content

from templates.devcraft_template import generate_devcraft_html
from templates.cybershield_template import generate_cybershield_html
from templates.datainsight_template import generate_datainsight_html
from config import PROFILE_PHOTOS_DIR

import shutil

router = APIRouter(prefix="/profile", tags=["Profile"])


# ---------------- CREATE PROFILE ----------------

@router.post("/")
def create_profile(
    full_name: str = Form(...),
    target_role: str = Form(...),
    tagline: str = Form(...),
    email: str = Form(...),
    linkedin_url: str = Form(...),
    github_url: str = Form(None),
    location: str = Form(None),
    experience_level: str = Form(...),
    skills: str = Form(...),
    projects: str = Form(...),
    degree: str = Form(...),
    college_name: str = Form(...),
    passout_year: str = Form(...),
    profile_photo: UploadFile = File(None),
    db: Session = Depends(get_db)
):

    photo_path = None

    if profile_photo:
        file_location = PROFILE_PHOTOS_DIR / profile_photo.filename

        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(profile_photo.file, buffer)

        photo_path = str(file_location.relative_to(PROFILE_PHOTOS_DIR.parent.parent))

    new_profile = UserProfile(
        full_name=full_name,
        target_role=target_role,
        tagline=tagline,
        email=email,
        linkedin_url=linkedin_url,
        github_url=github_url,
        location=location,
        experience_level=experience_level,
        skills=skills,
        projects=projects,
        degree=degree,
        college_name=college_name,
        passout_year=passout_year,
        profile_photo=photo_path
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    analysis = analyze_profile({
        "skills": skills,
        "experience_level": experience_level,
        "target_role": target_role
    })

    max_attempts = 2
    attempt = 0

    while attempt < max_attempts:

        content = generate_content(
            profile={
                "full_name": full_name,
                "target_role": target_role,
                "skills": skills,
                "projects": projects,
                "experience_level": experience_level,
                "email": email,
                "linkedin_url": linkedin_url,
                "github_url": github_url,
                "degree": degree,
                "college_name": college_name,
                "passout_year": passout_year
            },
            analysis=analysis
        )

        validation = validate_content(content, analysis)

        if validation["is_valid"]:
            break

        attempt += 1

    return {
        "profile_id": new_profile.id,
        "analysis": analysis,
        "content": content,
        "validation": validation,
        "attempts": attempt + 1
    }


# ---------------- GENERATE PORTFOLIO ----------------

@router.post("/generate-portfolio")
def generate_portfolio(

    template: str = Form(...),

    full_name: str = Form(...),
    target_role: str = Form(...),
    email: str = Form(...),
    linkedin_url: str = Form(...),
    github_url: str = Form(None),
    location: str = Form(None),

    skills: str = Form(...),
    experience_level: str = Form(...),

    experience_role: str = Form(...),
    experience_company: str = Form(...),
    experience_tasks: str = Form(...),
    experience_tools: str = Form(...),

    project_name: str = Form(...),
    project_problem: str = Form(...),
    project_tech: str = Form(...),
    project_features: str = Form(...),

    degree: str = Form(...),
    college_name: str = Form(...),
    passout_year: str = Form(...),

    cert_name: str = Form(None),
    cert_issuer: str = Form(None),
    cert_year: str = Form(None),

    db: Session = Depends(get_db)
):

    analysis = analyze_profile({
        "skills": skills,
        "experience_level": experience_level,
        "target_role": target_role
    })

    profile = {
        "full_name": full_name,
        "target_role": target_role,
        "email": email,
        "linkedin_url": linkedin_url,
        "github_url": github_url,
        "location": location,

        "skills": skills,
        "experience_level": experience_level,

        "experience_role": experience_role,
        "experience_company": experience_company,
        "experience_tasks": experience_tasks,
        "experience_tools": experience_tools,

        "project_name": project_name,
        "project_problem": project_problem,
        "project_tech": project_tech,
        "project_features": project_features,

        "degree": degree,
        "college_name": college_name,
        "passout_year": passout_year,

        "cert_name": cert_name,
        "cert_issuer": cert_issuer,
        "cert_year": cert_year
    }

    content = generate_content(profile, analysis)

    validation = validate_content(content, analysis)

    # -------- TEMPLATE SELECTION --------

    if template == "devcraft":
        html = generate_devcraft_html(content)
    elif template == "cybershield":
        html = generate_cybershield_html(content)
    elif template == "datainsight":
        html = generate_datainsight_html(content)
    else:
        html = generate_devcraft_html(content)

    file_info = save_generated_portfolio(html, full_name, target_role)

    return {
        "message": "Portfolio generated successfully",
        "preview_html": html,
        "download_url": file_info["download_url"],
        "file_name": file_info["file_name"],
        "template_used": template,
        "validation": validation
    }
