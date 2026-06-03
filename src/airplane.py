from dataclasses import dataclass


@dataclass
class Airplane:
    """Класс для описания самолёта."""

    icao24: str
    callsign: str
    origin_country: str
    velocity: float
    baro_altitude: float

    def __post_init__(self) -> None:
        """Валидация данных после создания объекта."""
        if not isinstance(self.icao24, str):
            raise TypeError("ICAO24 должен быть строкой")

        if not isinstance(self.callsign, str):
            raise TypeError("Позывной должен быть строкой")

        if not isinstance(self.origin_country, str):
            raise TypeError("Страна регистрации должна быть строкой")

        if not isinstance(self.velocity, (int, float)):
            raise TypeError("Скорость должна быть числом")

        if not isinstance(self.baro_altitude, (int, float)):
            raise TypeError("Высота должна быть числом")

        if self.velocity < 0:
            raise ValueError("Скорость не может быть отрицательной")

        if self.baro_altitude < 0:
            raise ValueError("Высота не может быть отрицательной")

    def __lt__(self, other: "Airplane") -> bool:
        """Сравнение самолётов по скорости."""
        return self.velocity < other.velocity

    def __gt__(self, other: "Airplane") -> bool:
        """Сравнение самолётов по высоте."""
        return self.baro_altitude > other.baro_altitude

    def __str__(self) -> str:
        """Человекочитаемое представление самолёта."""
        callsign = self.callsign or "Без позывного"
        return (
            f"{callsign} | "
            f"страна: {self.origin_country} | "
            f"скорость: {self.velocity:.1f} м/с | "
            f"высота: {self.baro_altitude:.1f} м"
        )

    def to_dict(self) -> dict:
        """Преобразование объекта самолёта в словарь."""
        return {
            "icao24": self.icao24,
            "callsign": self.callsign,
            "origin_country": self.origin_country,
            "velocity": self.velocity,
            "baro_altitude": self.baro_altitude,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Airplane":
        """Создание объекта самолёта из словаря."""
        return cls(
            icao24=data["icao24"],
            callsign=data["callsign"],
            origin_country=data["origin_country"],
            velocity=data["velocity"],
            baro_altitude=data["baro_altitude"],
        )

    @classmethod
    def from_opensky_state(cls, state: list) -> "Airplane":
        """Создание объекта самолёта из данных OpenSky."""
        if len(state) < 10:
            raise ValueError("Недостаточно данных о самолёте")

        icao24 = state[0]
        callsign = (state[1] or "").strip()
        origin_country = state[2]
        baro_altitude = state[7] or 0
        velocity = state[9] or 0

        return cls(
            icao24=icao24,
            callsign=callsign,
            origin_country=origin_country,
            velocity=velocity,
            baro_altitude=baro_altitude,
        )
