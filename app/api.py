from fastapi import APIRouter

import renarda
import renardo
from app.schemas import (
    LettersRequest,
    LettersResponse,
    NumbersRequest,
    NumbersResponse,
)

router = APIRouter()


# Both solvers are CPU-bound and synchronous: keep these handlers as `def` so that
# FastAPI runs them in a worker thread instead of blocking the event loop.
@router.post("/numbers/solve", response_model=NumbersResponse)
def solve_numbers(payload: NumbersRequest) -> NumbersResponse:
    operations, result = renardo.solve(payload.bricks, payload.target)
    return NumbersResponse(operations=operations, result=result)


@router.post("/letters/solve", response_model=LettersResponse)
def solve_letters(payload: LettersRequest) -> LettersResponse:
    matches = renarda.solve(list(payload.letters.lower()))
    words, length = renarda.find_best(matches)
    return LettersResponse(words=words, length=length)
