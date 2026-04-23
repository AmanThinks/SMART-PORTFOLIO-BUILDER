from pydantic import BaseModel, EmailStr
from typing import Optional


class ProfileCreate(BaseModel):

    # Step 1 – Basic Info
    full_name: str
    target_role: str
    tagline: Optional[str] = None
    email: EmailStr
    linkedin_url: str
    location: Optional[str] = None

    # Step 2 – Experience
    experience_level: str

    # Step 3 – Skills (store as JSON string for now)
    skills: str

    # Step 4 – Projects
    projects: str

    # Step 5 – Education
    degree: str
    college_name: str
    passout_year: str


class ProfileResponse(ProfileCreate):
    id: int

    model_config = {
        "from_attributes": True
    }
