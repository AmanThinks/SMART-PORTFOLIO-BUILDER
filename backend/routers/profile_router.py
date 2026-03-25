from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
from database import get_db
from models.user_profile import UserProfile
from services.analysis_service import analyze_profile
import shutil
import os

router = APIRouter(prefix="/profile", tags=["Profile"])

UPLOAD_FOLDER = "uploads/profile_photos"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@router.post("/")
def create_profile(
    full_name: str = Form(...),
    target_role: str = Form(...),
    tagline: str = Form(...),
    email: str = Form(...),
    linkedin_url: str = Form(...),
    github_url: str = Form(None),
    location: str = Form(...),
    experience_level: str = Form(...),
    skills: str = Form(...),
    projects: str = Form(...),
    degree: str = Form(...),
    college_name: str = Form(...),
    passout_year: str = Form(...),
    profile_photo: UploadFile = File(None),
    db: Session = Depends(get_db)
):

    # -------- SAVE PROFILE PHOTO --------

    photo_path = None

    if profile_photo:
        file_location = f"{UPLOAD_FOLDER}/{profile_photo.filename}"

        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(profile_photo.file, buffer)

        photo_path = file_location


    # -------- SAVE PROFILE DATA --------

    new_profile = UserProfile(
        full_name=full_name,
        target_role=target_role,
        tagline=tagline,
        email=email,
        linkedin_url=linkedin_url,
        location=location,
        github_url=github_url,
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


    # -------- RUN AI ANALYSIS --------

    analysis = analyze_profile({
        "skills": skills,
        "projects": projects,
        "experience_level": experience_level
    })


    # -------- RETURN RESULT --------

    return {
        "profile_id": new_profile.id,
        "analysis": analysis
    }