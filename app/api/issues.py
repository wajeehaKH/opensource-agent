from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.database.models import Issue
from app.services.issue_service import IssueService
from app.schemas.pagination import PaginatedResponse
from app.schemas.issue import IssueResponse

from fastapi import HTTPException

from app.ai.issue_analyzer import IssueAnalyzer
from app.query.issue_query_service import IssueQueryService
from app.schemas.issue_analysis import IssueAnalysis


router = APIRouter(
    prefix="/issues",
    tags=["Issues"]
)


# @router.get("/")
# def list_issues(
#     db: Session = Depends(get_db)
# ):

#     issues = (
#         db.query(Issue)
#         .all()
#     )

#     return [
#         {
#             "id": issue.id,
#             "title": issue.title,
#             "body": issue.description,
#             "state": issue.state,
#             "repository_id": issue.repository_id
#         }
#         for issue in issues
#     ]

@router.get(
    "/",
    response_model=PaginatedResponse[IssueResponse]
)
def get_issues(
    page: int = 1,
    page_size: int = 20,
    db: Session = Depends(get_db)
):

    service = IssueQueryService(db)

    result = service.get_paginated(
        page,
        page_size
    )

    result["items"] = [
        {
            "id": issue.github_issue_id,
            "title": issue.title,
            "state": issue.state,
            "labels": issue.labels,
            "url": issue.issue_url,
        }
        for issue in result["items"]
    ]


    return result



@router.get("/search")
def search_issues(
    q: str,
    db: Session = Depends(get_db)
):

    service = IssueService(db)

    return service.search(q)

@router.post("/{issue_id}/analyze", response_model=IssueAnalysis)
def analyze_issue(
    issue_id: int,
    db: Session = Depends(get_db),
):
    service = IssueService(db)

    return service.analyze_issue(issue_id)
