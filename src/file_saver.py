from __future__ import annotations

import json
from abc import ABC, abstractmethod
from pathlib import Path

from src.airplane import Airplane


class BaseFileSaver(ABC):
    """Абстрактный класс для сохранения данных."""

    @abstractmethod
    def add_airplanes(self, airplanes: list[Airplane]) -> None:
        pass

    @abstractmethod
    def get_airplanes(self) -> list[Airplane]:
        pass

    @abstractmethod
    def delete_airplane(self, icao24: str) -> bool:
        pass


class JSONSaver(BaseFileSaver):
    """Сохранение, чтение и удаление самолётов из JSON."""

    def __init__(self, path: str | Path = "data/airplanes.json") -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def add_airplanes(self, airplanes: list[Airplane]) -> None:
        existing = {
            airplane.icao24: airplane for airplane in self.get_airplanes()
        }
        for airplane in airplanes:
            existing[airplane.icao24] = airplane
        self._write(list(existing.values()))

    def get_airplanes(self) -> list[Airplane]:
        if not self.path.exists():
            return []

        with self.path.open("r", encoding="utf-8") as file:
            try:
                raw_data = json.load(file)
            except json.JSONDecodeError:
                return []

        return [Airplane(**item) for item in raw_data]

    def delete_airplane(self, icao24: str) -> bool:
        airplanes = self.get_airplanes()
        filtered = [
            airplane for airplane in airplanes if airplane.icao24 != icao24
        ]
        self._write(filtered)
        return len(filtered) != len(airplanes)

    def _write(self, airplanes: list[Airplane]) -> None:
        with self.path.open("w", encoding="utf-8") as file:
            json.dump(
                [airplane.to_dict() for airplane in airplanes],
                file,
                ensure_ascii=False,
                indent=2,
            )
