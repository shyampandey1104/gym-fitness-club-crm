from typing import Optional
from pydantic import BaseModel, ConfigDict

class MemberBase(BaseModel):
    member_id: str
    full_name: str
    plan: str
    expiry_date: str
    fee_paid: float
    status: str

class MemberCreate(MemberBase):
    pass

class MemberOut(MemberBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class LeadBase(BaseModel):
    lead_name: str
    phone: str
    source: str
    trial_date: str
    status: str

class LeadCreate(LeadBase):
    pass

class LeadOut(LeadBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class PtSessionBase(BaseModel):
    session_code: str
    trainer_name: str
    member_name: str
    focus_area: str
    status: str

class PtSessionCreate(PtSessionBase):
    pass

class PtSessionOut(PtSessionBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class CheckInBase(BaseModel):
    member_id: str
    member_name: str
    branch: str
    entry_time: str
    status: str

class CheckInCreate(CheckInBase):
    pass

class CheckInOut(CheckInBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

