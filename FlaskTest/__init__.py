from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

from FastApiTest.database import BASE_DIR

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = 'supersecretkey'
    DB_PATH = os.path.join(BASE_DIR, "app.db")
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_PATH}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)


    from .AuthController import auth
    app.register_blueprint(auth, url_prefix="/")
    # import models here so SQLAlchemy knows them
    from .models.SystemModel import Users

    with app.app_context():
        db.create_all()
        # 👉 Insert default entries if table is empty
        if Users.query.count() == 0:
            Users.add("Test","User","Python Developer","test_user","test@gmail.com","12345")
            print("✅ Default users added to DB")
    return app
