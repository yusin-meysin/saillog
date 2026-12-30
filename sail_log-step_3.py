# === Stage 3: Хранилище в памяти ===
# Project: SailLog
import uuid


class SailingTrip:
    def __init__(self, boat, route, wind, date):
        self.id = str(uuid.uuid4())
        self.boat = boat
        self.route = route
        self.wind = wind
        self.date = date


class InMemorySailingTripStore:
    def __init__(self):
        self._trips = {}

    def add(self, trip):
        self._trips[trip.id] = trip

    def get(self, trip_id):
        return self._trips.get(trip_id)

    def list(self):
        return list(self._trips.values())


def main():
    store = InMemorySailingTripStore()

    trip1 = SailingTrip(
        boat="Мрия",
        route="Санкт-Петербург -> Котка",
        wind="СЗ, 5 м/с",
        date="2024-06-15",
    )
    store.add(trip1)

    trip2 = SailingTrip(
        boat="Фортуна",
        route="Рига -> Таллинн",
        wind="Ю, 8 м/с",
        date="2024-06-16",
    )
    store.add(trip2)

    print("Все выходы:")
    for trip in store.list():
        print(f"  [{trip.id[:8]}] {trip.boat}: {trip.route}, {trip.wind}, {trip.date}")

    print("\nВыход по ID:", trip1.id[:8])
    found = store.get(trip1.id)
    if found:
        print(f"  Яхта: {found.boat}")
        print(f"  Маршрут: {found.route}")

    missing = store.get("00000000-0000-0000-0000-000000000000")
    print("Отсутствующий выход:", missing)


if __name__ == "__main__":
    main()
