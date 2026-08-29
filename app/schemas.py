from typing import Annotated

from pydantic import BaseModel, Field

Brick = Annotated[int, Field(ge=1)]


class NumbersRequest(BaseModel):
    bricks: Annotated[list[Brick], Field(min_length=6, max_length=6)]
    target: Annotated[int, Field(ge=1)]


class NumbersResponse(BaseModel):
    operations: list[str]
    result: int


class LettersRequest(BaseModel):
    letters: Annotated[str, Field(pattern=r"^[A-Za-z]{10}$")]


class LettersResponse(BaseModel):
    words: list[str]
    length: int
