
from pydantic import BaseModel, ConfigDict
from typing import Literal


class CategoryCreate(BaseModel):
    user_id: int
    name: str
    type: Literal["income", "expense"]


class CategoryResponse(BaseModel):
    id: int
    user_id: int
    name: str
    type: Literal["income", "expense"]

    model_config = ConfigDict(from_attributes=True)


class CategoryUpdate(BaseModel):
    name: str | None = None
    type: Literal["income", "expense"] | None = None
