from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Integer, String
from app.database import Base

class Member(Base):
    __tablename__ = "members"
    id = Column(Integer, primary_key=True, index=True)
    member_id = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    plan = Column(String(255), nullable=False)
    expiry_date = Column(String(255), nullable=False)
    fee_paid = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Lead(Base):
    __tablename__ = "leads"
    id = Column(Integer, primary_key=True, index=True)
    lead_name = Column(String(255), nullable=False)
    phone = Column(String(255), nullable=False)
    source = Column(String(255), nullable=False)
    trial_date = Column(String(255), nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class PtSession(Base):
    __tablename__ = "trainers"
    id = Column(Integer, primary_key=True, index=True)
    session_code = Column(String(255), nullable=False)
    trainer_name = Column(String(255), nullable=False)
    member_name = Column(String(255), nullable=False)
    focus_area = Column(String(255), nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class CheckIn(Base):
    __tablename__ = "checkins"
    id = Column(Integer, primary_key=True, index=True)
    member_id = Column(String(255), nullable=False)
    member_name = Column(String(255), nullable=False)
    branch = Column(String(255), nullable=False)
    entry_time = Column(String(255), nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

