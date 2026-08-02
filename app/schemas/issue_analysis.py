from pydantic import BaseModel


class IssueAnalysis(BaseModel):
    summary: str | None = None
    category: str | None = None
    priority: str | None = None
    difficulty: str | None = None
    skills: list[str] = []
    good_first_issue: bool = False