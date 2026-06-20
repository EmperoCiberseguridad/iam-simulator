from database.db import SessionLocal
from models.user import User
from auth.password_handler import hash_password


def create_user(username, email, password):

    db = SessionLocal()

    user = User(
        username=username,
        email=email,
        password=hash_password(password)
    )

    db.add(user)
    db.commit()
