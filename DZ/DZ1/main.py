import uvicorn

from fastapi.openapi.docs import get_swagger_ui_html
from fastapi import FastAPI, Query, Body, status, HTTPException
from pydantic import BaseModel, ConfigDict
from typing import Dict, Any


app = FastAPI(docs_url=None)

hotels = [
    {"id": 1,  "title": "Сочи Марриотт",         "location": "Сочи"},
    {"id": 2,  "title": "Burj Al Arab",          "location": "Дубай"},
    {"id": 3,  "title": "Soneva Jani",           "location": "Мальдивы"},
    {"id": 4,  "title": "Кемпински Гранд Отель", "location": "Геленджик"},
    {"id": 5,  "title": "Four Seasons",          "location": "Москва"},
    {"id": 6,  "title": "Корстон",               "location": "Казань"},
    {"id": 7,  "title": "Астория",               "location": "Санкт-Петербург"},
    {"id": 8,  "title": "Рэдиссон Роза Хутор",   "location": "Красная Поляна"},
    {"id": 9,  "title": "Swissôtel Камелия",     "location": "Сочи"},
    {"id": 10, "title": "Ялта-Интурист",         "location": "Ялта"},
    {"id": 11, "title": "Прибой",                "location": "Анапа"},
    {"id": 12, "title": "Азимут Отель",          "location": "Екатеринбург"},
    {"id": 13, "title": "Парк Инн",              "location": "Новосибирск"},
    {"id": 14, "title": "Космос",                "location": "Москва"},
    {"id": 15, "title": "Мираж",                 "location": "Казань"},
    {"id": 16, "title": "Октябрьская",           "location": "Нижний Новгород"},
    {"id": 17, "title": "Anantara Veli",         "location": "Мальдивы"},
    {"id": 18, "title": "Patong Beach Hotel",    "location": "Пхукет"},
    {"id": 19, "title": "Hilton Istanbul",       "location": "Стамбул"},
    {"id": 20, "title": "Rixos Premium",         "location": "Анталья"},
    {"id": 21, "title": "Sunrise Resort",        "location": "Шарм-эль-Шейх"},
    {"id": 22, "title": "Amathus Beach",         "location": "Лимассол"},
    {"id": 23, "title": "Домбай Палас",          "location": "Домбай"},
    {"id": 24, "title": "Байкал Хостел",         "location": "Иркутск"},
    {"id": 25, "title": "Алтай Резорт",          "location": "Горно-Алтайск"},
    {"id": 26, "title": "Океан",                 "location": "Владивосток"},
    {"id": 27, "title": "Ритц-Карлтон",          "location": "Москва"},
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

@app.patch("/hotels/{hotel_id}",
           status_code=status.HTTP_200_OK,
           summary='Частичное изменение данных отеля',
           description='Описание подробное')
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

@app.get('/docs', include_in_schema=False)
async def custom_swagger_ui_html():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " - Swagger UI",
        oauth2_redirect_url=app.swagger_ui_oauth2_redirect_url,
        swagger_js_url="https://unpkg.com/swagger-ui-dist@5/swagger-ui-bundle.js",
        swagger_css_url="https://unpkg.com/swagger-ui-dist@5/swagger-ui.css",
    )


if __name__ == "__main__":
    uvicorn.run("main:app", port=8080, reload=True)

