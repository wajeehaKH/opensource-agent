from pydantic import BaseModel


class IssueResponse(BaseModel):
    id: int
    title: str
    state: str
    labels: str | None = None
    url: str

    model_config = {
        "from_attributes": True
    }


class RankedIssueResponse(BaseModel):
    score: int
    title: str
    labels: str | None = None
    url: str
