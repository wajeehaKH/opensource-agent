from pydantic import BaseModel


class RepositoryResponse(BaseModel):
    id: int
    owner: str
    name: str
    language: str | None = None
    category: str | None = None

    model_config = {
        "from_attributes": True
    }
