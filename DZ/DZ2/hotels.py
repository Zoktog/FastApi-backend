from fastapi import HTTPException, status, Query, Body, APIRouter
from schemas.hotels import  Hotel, HotelPATH
from const import create_hotel_example
router = APIRouter(prefix='/hotels', tags=['Отели'])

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

FIRST_PAGE =  1
ITEMS_ON_PAGE = 10


@router.get(path="", status_code=status.HTTP_200_OK)
def get_hotels(hotel_id: int | None = Query(None, description="Айдишник"),
               title: str | None = Query(None, description="Название отеля"),
               page: int = FIRST_PAGE,
               per_page: int = ITEMS_ON_PAGE,
               ):
    hotels_ = []
    for hotel in hotels:
        if hotel_id and hotel["id"] != hotel_id:
            continue
        if title and hotel["title"] != title:
            continue
        hotels_.append(hotel)
    first = (page - 1) * per_page
    last = first + per_page
    return hotels_[first:last]


@router.post(path="", status_code=status.HTTP_201_CREATED)
def create_hotel(hotel_data: Hotel = Body(openapi_examples=create_hotel_example)):
    global hotels
    hotels.append({"id": hotels[-1]["id"] + 1,
                   "title": hotel_data.title,
                   "location": hotel_data.location
                   })
    return {"status": "OK"}


@router.put(path='/{hotel_id}', status_code=status.HTTP_200_OK)
def replace_hotel(hotel_id: int, hotel_data: Hotel):
    global hotels

    for i, h in enumerate(hotels):
        if h["id"] == hotel_id:
            hotels[i] = {"id": hotel_id, **hotel_data}
            return hotels[i]

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Отель не найден"
    )

@router.patch(path="/{hotel_id}",
              status_code=status.HTTP_200_OK,
              summary='Частичное изменение данных отеля',
              description='Описание подробное')
def partial_update_hotel(hotel_id: int, update_data: HotelPATH):

    for hotel in hotels:
        if hotel["id"] == hotel_id:
            update_dict = update_data.model_dump(exclude_unset=True)
            hotel.update(update_dict)
            return hotel

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Отель не найден"
    )


@router.delete(path="/hotels/{hotel_id}", status_code=status.HTTP_200_OK)
def delete_hotel(hotel_id: int):
    global hotels
    hotels = [hotel for hotel in hotels if hotel["id"] != hotel_id]
    return {"status": "OK"}