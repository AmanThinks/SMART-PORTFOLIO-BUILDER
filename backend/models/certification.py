from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Certification(Base):
    __tablename__ = "certifications"

    id = Column(Integer, primary_key=True, index=True)
    profile_id = Column(Integer, ForeignKey("user_profiles.id"), nullable=False)

    certification_name = Column(String(150), nullable=False)
    issuer = Column(String(150), nullable=False)
    year = Column(String(10), nullable=False)
    certificate_file_path = Column(String(255), nullable=False)