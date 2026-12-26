# === Stage 1: Каркас модуля ===
# Project: SailLog
from datetime import date
from dataclasses import dataclass, field


@dataclass
class SailTrip:
    yacht: str
    route: str
    wind: str
    date: date


def make_demo_trips():
    trips = [
        SailTrip("Ирида", "Белое море", "северо-западный", date(2024, 6, 12)),
        SailTrip("Волна", "Онежское озеро", "южный", date(2024, 7, 3)),
        SailTrip("Морская роза", "Чёрное море", "западный", date(2024, 8, 20)),
    ]
    return trips


def main():
    trips = make_demo_trips()
    for trip in trips:
        print(f"Яхта {trip.yacht}: маршрут {trip.route}, "
              f"ветер {trip.wind}, дата {trip.date}")


if __name__ == "__main__":
    main()
