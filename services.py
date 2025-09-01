from sqlalchemy.orm import Session
from models import UniqueID  # Your SQLAlchemy model
from typing import Optional, List
from datetime import date

def get_user_by_nid(db: Session, nid: int) -> Optional[UniqueID]:
    """Fetch a user by their 13-digit NID."""
    return db.query(UniqueID).filter(UniqueID.nid == nid).first()


def get_user_by_details(
    db: Session,
    name: Optional[str] = None,
    f_name: Optional[str] = None,
    m_name: Optional[str] = None,
    dob: Optional[date] = None,
    union_code: Optional[str] = None,
    upazila_code: Optional[str] = None,
    district_code: Optional[str] = None,
) -> List[UniqueID]:
    """Fetch users filtered by provided personal and location details."""
    query = db.query(UniqueID)

    if name:
        query = query.filter(UniqueID.name == name)
    if f_name:
        query = query.filter(UniqueID.f_name == f_name)
    if m_name:
        query = query.filter(UniqueID.m_name == m_name)
    if dob:
        query = query.filter(UniqueID.dob == dob)
    if union_code:
        query = query.filter(UniqueID.union_code == union_code)
    if upazila_code:
        query = query.filter(UniqueID.upazila_code == upazila_code)
    if district_code:
        query = query.filter(UniqueID.district_code == district_code)

    return query.all()
