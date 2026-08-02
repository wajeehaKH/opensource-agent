from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.database.models import Issue
from app.ai.issue_analyzer import IssueAnalyzer
from app.query.issue_query_service import IssueQueryService

analyzer = IssueAnalyzer()


class IssueService:

    def __init__(self, db: Session):
        self.db = db
        self.query_service = IssueQueryService(db)
        self.analyzer = IssueAnalyzer()


    def search(self, query: str):

        return (
            self.db.query(Issue)
            .filter(
                Issue.title.ilike(f"%{query}%")
            )
            .all()
        )


    def analyze_issue(
        self,
        issue_id: int,
    ):

        query_service = IssueQueryService(self.db)

        issue = self.query_service.get_by_id(issue_id)

        if issue is None:
            raise HTTPException(
                status_code=404,
                detail="Issue not found",
            )

        return self.analyzer.analyze(issue)