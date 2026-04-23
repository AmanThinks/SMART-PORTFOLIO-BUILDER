from sqlalchemy import Column, Integer, String, Text
from database import Base

class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)

    # Step 1 - Basic Info
    full_name = Column(String(150), nullable=False)
    target_role = Column(String(100), nullable=False)
    tagline = Column(String(255), nullable=True)
    email = Column(String(150), nullable=False)
    linkedin_url = Column(String(255), nullable=False)
    github_url = Column(String(255), nullable=True)
    location = Column(String(100), nullable=True)

    # Profile Photo
    profile_photo = Column(String(255), nullable=True)

    # Step 2 - Experience
    experience_level = Column(String(50), nullable=False)

    # Step 3 - Skills
    skills = Column(Text, nullable=False)

    # Step 4 - Projects
    projects = Column(Text, nullable=False)

    # Step 5 - Education
    degree = Column(String(150), nullable=False)
    college_name = Column(String(150), nullable=False)
    passout_year = Column(String(10), nullable=False)

  