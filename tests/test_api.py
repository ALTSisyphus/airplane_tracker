from unittest.mock import Mock, patch

import pytest

from src.api import NominatimAPI, OpenSkyAPI
from src.airplane import Airplane


def test_nominatim_get_bounding_box():
    mock_response = Mock()
    mock_response.json.return_value = [
        {"boundingbox": ["10", "20", "30", "40"]}
    ]
    mock_response.raise_for_status.return_value = None

    with patch("src.api.requests.get", return_value=mock_response):
        api = NominatimAPI()
        assert api.get_bounding_box("Russia") == (10.0, 20.0, 30.0, 40.0)


def test_nominatim_country_not_found():
    mock_response = Mock()
    mock_response.json.return_value = []
    mock_response.raise_for_status.return_value = None

    with patch("src.api.requests.get", return_value=mock_response):
        api = NominatimAPI()
        with pytest.raises(ValueError):
            api.get_data("Unknown")


def test_opensky_get_airplanes():
    mock_response = Mock()
    mock_response.json.return_value = {
        "states": [
            [
                "abc123",
                "AFL123",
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
        ]
    }
    mock_response.raise_for_status.return_value = None

    with patch("src.api.requests.get", return_value=mock_response):
        api = OpenSkyAPI()
        result = api.get_airplanes(10, 20, 30, 40)

    assert result == [Airplane("abc123", "AFL123", "Russia", 200, 10000)]


def test_opensky_skips_invalid_states():
    mock_response = Mock()
    mock_response.json.return_value = {"states": [["bad"]]}
    mock_response.raise_for_status.return_value = None

    with patch("src.api.requests.get", return_value=mock_response):
        api = OpenSkyAPI()
        assert api.get_airplanes(10, 20, 30, 40) == []
