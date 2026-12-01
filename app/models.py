from sqlalchemy import Column, Integer, String, Date, Text
from .database import Base

class JobApplication(Base):
    __tablename__ = "job_applications"

    id = Column(Integer, primary_key=True, index=True)
    company = Column(String(100), nullable=False)
    role = Column(String(100), nullable=False)
    applied_on = Column(Date, nullable=False)
    status = Column(String(30), nullable=False, default="Applied")
    notes = Column(Text, nullable=True)
