from datetime import datetime, timezone
from sqlalchemy import DateTime, Column, Integer, String
from ..database import Base
from sqlalchemy.orm import Session

class Users(Base):
    __tablename__ = 'adm_users'

    id = Column(Integer, primary_key=True, name='ID', autoincrement=True)
    FirstName = Column(String(50), nullable=False)
    LastName = Column(String(50), nullable=False)
    Designation = Column(String(40), nullable=False, default='Company Employee')
    Username = Column(String(25), unique=True, nullable=False)
    Email = Column(String(120), unique=True, nullable=False)
    Password = Column(String(255), nullable=False)
    CreatedDT = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # method to get user by email
    @classmethod
    def get_by_email(cls, db: Session, email: str):
        return db.query(cls).filter(cls.Email == email).first()
