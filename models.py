from sqlalchemy import (
    Boolean, Column, Integer, String, Date, BigInteger, event
)
from database import Base
import random

class UniqueID(Base):
    __tablename__ = "nid"

    id = Column(Integer, primary_key=True, index=True)
    nid = Column(BigInteger, unique=True, nullable=False, index=True)  # Auto-generated
    f_name = Column(String(255), nullable=True)
    m_name = Column(String(255), nullable=True)
    name = Column(String(255), index=True)
    address = Column(String(255), index=False)
    dob = Column(Date, nullable=True)
    union_code = Column(String(10), nullable=True)
    upazila_code = Column(String(10), nullable=True)
    district_code = Column(String(10), nullable=True)
    is_active = Column(Boolean, default=False)

# --- Helper Function to Generate 13-digit NID ---
def generate_13_digit_nid():
    return random.randint(10**12, 10**13 - 1)

# --- SQLAlchemy Event Listener to Auto-Generate NID ---
@event.listens_for(UniqueID, "before_insert")
def receive_before_insert(mapper, connection, target):
    if not target.nid:
        target.nid = generate_13_digit_nid()
