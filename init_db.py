from app.database.connection import engine
from app.database.base import Base

from app.database.models import Repository, Issue


print("Creating database tables...")

Base.metadata.create_all(
    bind=engine
)

print("Database ready")
