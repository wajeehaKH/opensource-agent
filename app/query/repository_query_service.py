from sqlalchemy.orm import Session

from app.database.models import Repository


class RepositoryQueryService:

    def __init__(self, db: Session):
        self.db = db


    def get_paginated(
        self,
        page: int = 1,
        page_size: int = 20
    ):

        offset = (page - 1) * page_size


        total = (
            self.db.query(Repository)
            .count()
        )


        repositories = (
            self.db.query(Repository)
            .offset(offset)
            .limit(page_size)
            .all()
        )


        return {
            "total": total,
            "page": page,
            "page_size": page_size,
            "items": repositories,
        }
