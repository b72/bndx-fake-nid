from pydantic import BaseModel, Field, conint, constr
from typing import Optional
from datetime import date

# --- Shared Base Schema ---
class UniqueIDBase(BaseModel):
    name: str
    f_name: Optional[str] = None
    m_name: Optional[str] = None
    address: Optional[str] = None
    dob: Optional[date] = None
    union_code: Optional[str] = None
    upazila_code: Optional[str] = None
    district_code: Optional[str] = None
    is_active: Optional[bool] = False

# --- Schema for Creating a New Record ---
class UniqueIDCreate(UniqueIDBase):
    pass  # 'nid' will be auto-generated; no need to pass it

# --- Schema for Updating a Record ---
class UniqueIDUpdate(BaseModel):
    name: Optional[str] = None
    f_name: Optional[str] = None
    m_name: Optional[str] = None
    address: Optional[str] = None
    dob: Optional[date] = None
    union_code: Optional[str] = None
    upazila_code: Optional[str] = None
    district_code: Optional[str] = None
    is_active: Optional[bool] = None

# --- Schema for Response ---
class UniqueIDResponse(UniqueIDBase):
    id: int
    nid: conint(ge=10**12, le=10**13 - 1)  # Ensure 13-digit numeric
    class Config:
        orm_mode = True
