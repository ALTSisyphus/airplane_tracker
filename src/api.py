from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

import requests

from src.airplane import Airplane


class BaseAPI(ABC):
    """Абстрактный класс для работы с внешними API."""

    @abstractmethod
    def get_data(self, *args: Any, **kwargs: Any) -> Any:
        pass


class NominatimAPI(BaseAPI):
    """Клиент Nominatim для получения boundingbox страны."""

    URL = "https://nominatim.openstreetmap.org/search"

    def __init__(self, user_agent: str = "skypro-airplane-tracker") -> None:
        self.headers = {"User-Agent": user_agent}

    def get_data(self, country: str) -> dict:
        params = {"q": country, "format": "json", "limit": 1}
        response = requests.get(
            self.URL, params=params, headers=self.headers, timeout=15
        )
        response.raise_for_status()
        data = response.json()
        if not data:
            raise ValueError(f"Страна не найдена: {country}")
        return data[0]

    def get_bounding_box(
        self, country: str
    ) -> tuple[float, float, float, float]:
        data = self.get_data(country)
        south, north, west, east = data["boundingbox"]
        return float(south), float(north), float(west), float(east)


class OpenSkyAPI(BaseAPI):
    """Клиент OpenSky для получения самолётов внутри прямоугольника."""

    URL = "https://opensky-network.org/api/states/all"

    def get_data(
        self, south: float, north: float, west: float, east: float
    ) -> dict:
        params = {"lamin": south, "lamax": north, "lomin": west, "lomax": east}
        response = requests.get(self.URL, params=params, timeout=15)
        response.raise_for_status()
        return response.json()

    def get_airplanes(
        self, south: float, north: float, west: float, east: float
    ) -> list[Airplane]:
        data = self.get_data(south, north, west, east)
        states = data.get("states") or []
        airplanes: list[Airplane] = []

        for state in states:
            try:
                airplanes.append(Airplane.from_opensky_state(state))
            except (ValueError, TypeError):
                continue

        return airplanes
