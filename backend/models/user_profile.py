# backend/models/user_profile.py

from sqlalchemy import Column, Integer, String, Text
from database import Base

class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    skills = Column(Text, nullable=False)
    experience_level = Column(String(50), nullable=False)
    career_goal = Column(Text, nullable=True)
    projects = Column(Text, nullable=True)