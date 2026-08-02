from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.database.models import Repository


router = APIRouter(
    prefix="/repositories",
    tags=["Repositories"]
)


@router.get("/")
def list_repositories(
    db: Session = Depends(get_db)
):

    repositories = (
        db.query(Repository)
        .all()
    )

    return [
        {
            "id": repo.id,
            "owner": repo.owner,
            "name": repo.name,
            "full_name": repo.full_name,
            "language": repo.language,
            "category": repo.category,
        }
        for repo in repositories
    ]



@router.get("/{owner}/{name}")
def get_repository(
    owner: str,
    name: str,
    db: Session = Depends(get_db)
):

    repository = (
        db.query(Repository)
        .filter(
            Repository.owner == owner,
            Repository.name == name
        )
        .first()
    )


    if not repository:
        raise HTTPException(
            status_code=404,
            detail="Repository not found"
        )


    return {
        "id": repository.id,
        "owner": repository.owner,
        "name": repository.name,
        "full_name": repository.full_name,
        "description": repository.description,
        "language": repository.language,
        "category": repository.category,
        # "active": repository.active,
        "stars": repository.stars_count,
        # "forks": repository.forks,
        # "open_issues": repository.open_issues,
        # "last_synced_at": repository.last_synced_at

    }
