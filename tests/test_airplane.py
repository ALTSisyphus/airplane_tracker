import pytest

from src.airplane import Airplane


def test_airplane_creation():
    airplane = Airplane("abc123", "AFL123", "Russia", 200.5, 10000.0)

    assert airplane.icao24 == "abc123"
    assert airplane.callsign == "AFL123"
    assert airplane.origin_country == "Russia"
    assert airplane.velocity == 200.5
    assert airplane.baro_altitude == 10000.0


def test_airplane_validation_negative_velocity():
    with pytest.raises(ValueError):
        Airplane("abc123", "AFL123", "Russia", -1, 10000)


def test_airplane_validation_negative_altitude():
    with pytest.raises(ValueError):
        Airplane("abc123", "AFL123", "Russia", 100, -10)


def test_airplane_comparison_by_altitude_and_velocity():
    low = Airplane("a", "LOW", "Russia", 300, 5000)
    high = Airplane("b", "HIGH", "Russia", 200, 10000)

    assert high > low


def test_airplane_to_dict():
    airplane = Airplane("abc123", "AFL123", "Russia", 200.5, 10000.0)

    assert airplane.to_dict() == {
        "icao24": "abc123",
        "callsign": "AFL123",
        "origin_country": "Russia",
        "velocity": 200.5,
        "baro_altitude": 10000.0,
    }


def test_airplane_from_opensky_state():
    state = [
        "abc123",
        "AFL123 ",
        "Russia",
        None,
        None,
        None,
        None,
        10000,
        None,
        200,
        None,
        None,
        None,
        None,
    ]
    airplane = Airplane.from_opensky_state(state)

    assert airplane.callsign == "AFL123"
    assert airplane.velocity == 200
    assert airplane.baro_altitude == 10000


def test_airplane_from_short_state_raises_error():
    with pytest.raises(ValueError):
        Airplane.from_opensky_state(["abc123"])
