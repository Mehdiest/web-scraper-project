from pydantic import BaseModel, Field, HttpUrl
from typing import List


class BookItem(BaseModel):
    title: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    url: str


class ScrapeResponse(BaseModel):
    pages: str
    count: int
    data: List[BookItem]