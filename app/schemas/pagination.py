from pydantic import BaseModel, Field
from typing import Generic, TypeVar


T = TypeVar("T")


class PaginatedResponse(BaseModel, Generic[T]):

    total: int

    page: int = Field(
        ge=1
    )

    page_size: int = Field(
        ge=1
    )

    items: list[T]
