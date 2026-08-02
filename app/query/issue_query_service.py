from sqlalchemy.orm import Session
from app.database.models import Issue, Repository



class IssueQueryService:

    def __init__(self, db: Session):
        self.db = db


    def get_paginated(
        self,
        page: int = 1,
        page_size: int = 20
    ):

        offset = (page - 1) * page_size


        total = (
            self.db.query(Issue)
            .count()
        )


        issues = (
            self.db.query(Issue)
            .offset(offset)
            .limit(page_size)
            .all()
        )


        return {
            "total": total,
            "page": page,
            "page_size": page_size,
            "items": issues,
        }
    
    def get_by_id(
        self,
        issue_id: int,
    ):
        return (
            self.db.query(Issue)
            .filter(Issue.github_issue_id == issue_id)
            .first()
        )
    def get_filtered(
        self,
        page: int = 1,
        page_size: int = 20,
        state: str | None = None,
        label: str | None = None,
        repository: str | None = None,
        sort: str | None = None,
    ):


        query = self.db.query(Issue)


        if state:
            query = query.filter(
                Issue.state == state
            )


        if label:
            query = query.filter(
                Issue.labels.ilike(
                    f"%{label}%"
                )
            )


        if repository:
            query = query.join(
                Issue.repository
            ).filter(
                Repository.full_name.ilike(
                    f"%{repository}%"
                )
            )

        if sort == "created_at":

            query = query.order_by(
                Issue.created_at.desc()
            )


        elif sort == "updated_at":

            query = query.order_by(
                Issue.updated_at.desc()
            )

        total = query.count()


        offset = (page - 1) * page_size


        issues = (
            query
            .offset(offset)
            .limit(page_size)
            .all()
        )


        return {
            "total": total,
            "page": page,
            "page_size": page_size,
            "items": issues,
        }

