from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from FastApiTest.database import get_db
from FastApiTest.models.SystemModel import Users

router = APIRouter()


@router.get("/user/{email}")
def read_user(email: str, db: Session = Depends(get_db)):
    user = Users.get_by_email(db, email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


