from pydantic import BaseModel, Field

FIRST_PAGE = 0
ITEMS_ON_PAGE = 10

class Hotel(BaseModel):
    title: str
    location: str

class HotelPATH(BaseModel):
    title: str | None = Field(None)
    location: str | None = Field(None)