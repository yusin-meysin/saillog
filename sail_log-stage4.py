# === Stage 4: Удаление и восстановление ===
# Project: SailLog
from datetime import date


class SailLogError(Exception):
    """База для ошибок SailLog."""


class BoatNotFound(SailLogError):
    """Яхта не найдена."""


class SailingTrip:
    """Выход на яхте с мягким удалением и восстановлением."""

    def __init__(self, boat, route, wind, start_date):
        self._id = None
        self.boat = boat
        self.route = route
        self.wind = wind
        self.start_date = start_date
        self._is_deleted = False

    @property
    def id(self):
        return self._id

    @property
    def is_deleted(self):
        return self._is_deleted

    def delete(self):
        """Мягкое удаление: помечаем сущность, не удаляя данные."""
        if self._is_deleted:
            return
        self._is_deleted = True

    def restore(self):
        """Восстанавливаем ранее удалённую сущность."""
        if not self._is_deleted:
            return
        self._is_deleted = False

    def as_dict(self):
        """Серализуемое представление сущности."""
        return {
            "id": self._id,
            "boat": self.boat,
            "route": self.route,
            "wind": self.wind,
            "start_date": self.start_date,
            "is_deleted": self._is_deleted,
        }


class SailLog:
    """Управление выходами с поддержкой мягкого удаления."""

    def __init__(self):
        self._trips = {}

    def add_trip(self, boat, route, wind, start_date):
        """Добавляет новый выход и возвращает его."""
        trip = SailingTrip(boat, route, wind, start_date)
        self._trips[trip.id] = trip
        return trip

    def delete_trip(self, trip_id):
        """Мягко удаляет выход по идентификатору."""
        trip = self._trips.get(trip_id)
        if trip is None:
            raise SailLogError(f"Выход с id {trip_id} не найден")
        trip.delete()
        return trip

    def restore_trip(self, trip_id):
        """Восстанавливает ранее удалённый выход по идентификатору."""
        trip = self._trips.get(trip_id)
        if trip is None or not trip.is_deleted:
            raise SailLogError(f"Выход с id {trip_id} не найден или не удалён")
        trip.restore()
        return trip

    def get_active_trips(self):
        """Возвращает только активные (не удалённые) выходы."""
        return {k: v for k, v in self._trips.items() if not v.is_deleted}

    def get_deleted_trips(self):
        """Возвращает только удалённые выходы."""
        return {k: v for k, v in self._trips.items() if v.is_deleted}

    def list_trips(self, deleted=False):
        """Выводит список выходов в консоль."""
        trips = self.get_deleted_trips() if deleted else self.get_active_trips()
        if not trips:
            print("Список пуст")
            return
        for trip in trips.values():
            print(f"#{trip.id} {trip.boat} {trip.route} {trip.wind} {trip.start_date} "
                  f"{'(удалён)' if trip.is_deleted else '(активен)'}")


if __name__ == "__main__":
    log = SailLog()
    trip = log.add_trip("Mistral", "Дунай", "Сев 3 балла", date(2024, 5, 12))
    print(trip.as_dict())
    log.delete_trip(trip.id)
    print(log.get_active_trips())
    log.restore_trip(trip.id)
    print(log.get_active_trips())
