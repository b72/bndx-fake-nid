from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Annotated

from database import get_db
from services import get_user_by_nid
from schemas import UniqueIDResponse, UniqueIDCreate
from models import UniqueID

router = APIRouter()

@router.get("/users/by-nid/{nid}", response_model=UniqueIDResponse)
def read_user_by_nid(nid: int, db: Annotated[Session, Depends(get_db)]):
    if len(str(nid)) != 13:
        raise HTTPException(status_code=400, detail="NID must be a 13-digit number.")
    
    user = get_user_by_nid(db, nid)
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")
    
    return user

@router.post("/users/", response_model=UniqueIDResponse, status_code=201)
def create_user(user_in: UniqueIDCreate, db: Annotated[Session, Depends(get_db)]):
    user = UniqueID(**user_in.dict())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
