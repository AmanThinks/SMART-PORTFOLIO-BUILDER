from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.user_profile import UserProfile
from schemas.profile_schema import ProfileCreate, ProfileResponse

router = APIRouter(prefix="/profile", tags=["Profile"])


@router.post("/", response_model=ProfileResponse)
def create_profile(profile: ProfileCreate, db: Session = Depends(get_db)):
    new_profile = UserProfile(
        full_name=profile.full_name,
        email=profile.email,
        bio=profile.bio
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return new_profile