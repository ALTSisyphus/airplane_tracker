from src.airplane import Airplane
from src.file_saver import JSONSaver


def test_json_saver_add_and_get_airplanes(tmp_path):
    path = tmp_path / "airplanes.json"
    saver = JSONSaver(path)
    airplane = Airplane("a", "A", "Russia", 100, 1000)

    saver.add_airplanes([airplane])

    assert saver.get_airplanes() == [airplane]


def test_json_saver_does_not_duplicate_by_icao24(tmp_path):
    path = tmp_path / "airplanes.json"
    saver = JSONSaver(path)
    old = Airplane("a", "A", "Russia", 100, 1000)
    new = Airplane("a", "A2", "Russia", 200, 2000)

    saver.add_airplanes([old])
    saver.add_airplanes([new])

    airplanes = saver.get_airplanes()
    assert len(airplanes) == 1
    assert airplanes[0].callsign == "A2"


def test_json_saver_delete_airplane(tmp_path):
    path = tmp_path / "airplanes.json"
    saver = JSONSaver(path)
    airplane = Airplane("a", "A", "Russia", 100, 1000)
    saver.add_airplanes([airplane])

    assert saver.delete_airplane("a") is True
    assert saver.get_airplanes() == []


def test_json_saver_delete_missing_airplane(tmp_path):
    path = tmp_path / "airplanes.json"
    saver = JSONSaver(path)

    assert saver.delete_airplane("missing") is False


def test_json_saver_returns_empty_for_missing_file(tmp_path):
    saver = JSONSaver(tmp_path / "missing.json")

    assert saver.get_airplanes() == []
