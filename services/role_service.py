from database.db import SessionLocal
from models.role import Role


def create_role(name):

    db = SessionLocal()

    role = Role(name=name)

    db.add(role)
    db.commit()
