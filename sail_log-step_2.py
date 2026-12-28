# === Stage 2: Проверка полей ===
# Project: SailLog
import datetime

SAILING_DIRECTIONS = {
    "север": "N",
    "юг": "S",
    "восток": "E",
    "запад": "W",
    "северо-восток": "NE",
    "юго-восток": "SE",
    "юго-запад": "SW",
    "северо-запад": "NW",
}

VALID_YACHTS = {"молния", "ветеран", "парус", "альбатрос", "орёл"}


def normalize_sailing_direction(value):
    if value is None:
        raise ValueError("Ветер не может быть пустым")
    normalized = str(value).strip().lower()
    if normalized in SAILING_DIRECTIONS:
        return SAILING_DIRECTIONS[normalized]
    if normalized in SAILING_DIRECTIONS.values():
        return normalized
    raise ValueError(
        "Неизвестное направление ветра. "
        "Допустимы: север, юг, восток, запад, "
        "северо-восток, юго-восток, юго-запад, северо-запад"
    )


def normalize_yacht(value):
    if value is None:
        raise ValueError("Яхта не может быть пустой")
    normalized = str(value).strip().lower()
    if normalized not in VALID_YACHTS:
        raise ValueError(
            "Неизвестная яхта. "
            "Допустимы: молния, ветеран, парус, альбатрос, орёл"
        )
    return normalized


def normalize_route(value):
    if value is None:
        raise ValueError("Маршрут не может быть пустым")
    route = str(value).strip()
    if not route:
        raise ValueError("Маршрут не может быть пустым")
    return route


def normalize_date(value):
    if value is None:
        raise ValueError("Дата не может быть пустой")
    text = str(value).strip()
    if not text:
        raise ValueError("Дата не может быть пустой")
    for format in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
        try:
            datetime.datetime.strptime(text, format)
            return text
        except ValueError:
            continue
    raise ValueError(
        "Неверный формат даты. "
        "Используйте формат YYYY-MM-DD или DD.MM.YYYY"
    )


def normalize_sailing_log_entry(data):
    yacht = normalize_yacht(data.get("яхта"))
    route = normalize_route(data.get("маршрут"))
    wind = normalize_sailing_direction(data.get("ветер"))
    date = normalize_date(data.get("дата"))
    return {"яхта": yacht, "маршрут": route, "ветер": wind, "дата": date}
