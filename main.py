from database.db import engine

from models.user import User
from models.role import Role
from models.permission import Permission

User.metadata.create_all(bind=engine)
Role.metadata.create_all(bind=engine)
Permission.metadata.create_all(bind=engine)

print("IAM database initialized")
