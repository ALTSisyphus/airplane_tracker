from __future__ import annotations

from src.airplane import Airplane


def get_top_by_altitude(
    airplanes: list[Airplane], limit: int
) -> list[Airplane]:
    if limit <= 0:
        return []
    return sorted(
        airplanes, key=lambda airplane: airplane.baro_altitude, reverse=True
    )[:limit]


def get_top_by_velocity(
    airplanes: list[Airplane], limit: int
) -> list[Airplane]:
    if limit <= 0:
        return []
    return sorted(
        airplanes, key=lambda airplane: airplane.velocity, reverse=True
    )[:limit]


def filter_by_origin_country(
    airplanes: list[Airplane], country: str
) -> list[Airplane]:
    country_lower = country.strip().lower()
    return [
        airplane
        for airplane in airplanes
        if airplane.origin_country.lower() == country_lower
    ]


def format_airplanes(airplanes: list[Airplane]) -> str:
    if not airplanes:
        return "Самолёты не найдены."
    return "\n".join(
        f"{index}. {airplane}"
        for index, airplane in enumerate(airplanes, start=1)
    )
