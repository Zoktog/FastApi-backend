import uvicorn

from fastapi import FastAPI, Query, Body, status, HTTPException
from pydantic import BaseModel, ConfigDict
from typing import Dict, Any


app = FastAPI(docs_url=None)

hotels = [
    {"id": 1, "title": "Марриотт", "location": "Москва"},
    {"id": 2, "title": "Рэдиссон", "location": "СПб"},
]

class HotelUpdate(BaseModel):
    title: str | None = None
    location: str | None = None

    model_config = ConfigDict(extra="ignore")


@app.get("/hotels", status_code=status.HTTP_200_OK)
def get_hotels(hotel_id: int | None = Query(None, description="Айдишник"),
               title: str | None = Query(None, description="Название отеля")
               ):
    hotels_ = []
    for hotel in hotels:
        if hotel_id and hotel["id"] != hotel_id:
            continue
        if title and hotel["title"] != title:
            continue
        hotels_.append(hotel)
    return hotels_


@app.post("/hotels", status_code=status.HTTP_201_CREATED)
def create_hotel(title: str = Body(embed=True),):
    global hotels
    hotels.append({"id": hotels[-1]["id"] + 1,
                   "title": title
                   })
    return {"status": "OK"}

@app.put('/hotels/{hotel_id}', status_code=status.HTTP_200_OK)
def replace_hotel(hotel_id: int, hotel: Dict[str, Any] = Body(...)):
    global hotels

    for i, h in enumerate(hotels):
        if h["id"] == hotel_id:
            hotels[i] = {"id": hotel_id, **hotel}
            return hotels[i]

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Отель не найден"
    )

@app.patch("/hotels/{hotel_id}", status_code=status.HTTP_200_OK)
def partial_update_hotel(hotel_id: int, update_data: HotelUpdate):
    for hotel in hotels:
        if hotel["id"] == hotel_id:
            update_dict = update_data.model_dump(exclude_unset=True)
            hotel.update(update_dict)
            return hotel
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Отель не найден"
    )


@app.delete("/hotels/{hotel_id}", status_code=status.HTTP_200_OK)
def delete_hotel(hotel_id: int):
    global hotels
    hotels = [hotel for hotel in hotels if hotel["id"] != hotel_id]
    return {"status": "OK"}


if __name__ == "__main__":
    uvicorn.run("main:app", port=8080, reload=True)

