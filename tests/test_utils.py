from src.airplane import Airplane
from src.utils import (
    filter_by_origin_country,
    format_airplanes,
    get_top_by_altitude,
    get_top_by_velocity,
)


def make_airplanes():
    return [
        Airplane("a", "A", "Russia", 100, 1000),
        Airplane("b", "B", "Germany", 300, 3000),
        Airplane("c", "C", "Russia", 200, 2000),
    ]


def test_get_top_by_altitude():
    result = get_top_by_altitude(make_airplanes(), 2)

    assert [airplane.icao24 for airplane in result] == ["b", "c"]


def test_get_top_by_velocity():
    result = get_top_by_velocity(make_airplanes(), 2)

    assert [airplane.icao24 for airplane in result] == ["b", "c"]


def test_get_top_with_zero_limit():
    assert get_top_by_altitude(make_airplanes(), 0) == []
    assert get_top_by_velocity(make_airplanes(), 0) == []


def test_filter_by_origin_country():
    result = filter_by_origin_country(make_airplanes(), "russia")

    assert len(result) == 2
    assert all(airplane.origin_country == "Russia" for airplane in result)


def test_format_airplanes_empty():
    assert format_airplanes([]) == "Самолёты не найдены."


def test_format_airplanes_not_empty():
    text = format_airplanes(make_airplanes()[:1])

    assert "1." in text
    assert "страна: Russia" in text
