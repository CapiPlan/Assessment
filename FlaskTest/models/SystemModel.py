from datetime import datetime, UTC

from flask_login import UserMixin, current_user
from werkzeug.security import generate_password_hash

from .. import db

class Users(db.Model, UserMixin):
    __tablename__ = 'adm_users'
    id = db.Column(db.Integer, primary_key=True, name='ID', autoincrement=True)
    FirstName = db.Column(db.String(50), nullable=False)
    LastName = db.Column(db.String(50), nullable=False)
    Designation = db.Column(db.String(40), nullable=False, default='Company Employee')
    Username = db.Column(db.String(25), unique=True, nullable=False)
    Email = db.Column(db.String(120), unique=True, nullable=False)
    Password = db.Column(db.String(255), nullable=False)
    CreatedDT = db.Column(db.DateTime, default=datetime.now(UTC))

    @classmethod
    def add(cls,  FirstName, LastName, Designation, Username, Email, Password):
        transaction = cls(
            FirstName=FirstName,
            LastName=LastName,
            Designation=Designation,
            Username=Username,
            Email=Email,
            Password=generate_password_hash(Password, method='pbkdf2:sha256'),
        )
        db.session.add(transaction)
        return db.session.commit()
    @classmethod
    def get(cls,email):
        return cls.query.filter(cls.Email==email).first()