from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from FastApiTest.database import get_db
from FastApiTest.models.SystemModel import Users

router = APIRouter()


@router.get("/")
def root():
    return {"Hello World!."}


