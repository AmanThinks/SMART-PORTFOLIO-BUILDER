from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.certification import Certification
import shutil
import os

router = APIRouter(prefix="/certification", tags=["Certification"])

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@router.post("/")
def add_certification(
    profile_id: int = Form(...),
    certification_name: str = Form(...),
    issuer: str = Form(...),
    year: str = Form(...),
    certificate_file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    if certificate_file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files allowed")

    file_path = os.path.join(UPLOAD_FOLDER, certificate_file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(certificate_file.file, buffer)

    new_certification = Certification(
        profile_id=profile_id,
        certification_name=certification_name,
        issuer=issuer,
        year=year,
        certificate_file_path=file_path
    )

    db.add(new_certification)
    db.commit()
    db.refresh(new_certification)

    return {"message": "Certification added successfully"}