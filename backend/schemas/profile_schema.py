from pydantic import BaseModel
from typing import Optional

class ProfileCreate(BaseModel):
    name: str
    skills: str
    experience_level: str
    career_goal: Optional[str] = None
    projects: Optional[str] = None


class ProfileResponse(ProfileCreate):
    id: int

    model_config = {
        "from_attributes": True
    }