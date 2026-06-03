from __future__ import annotations

from src.api import NominatimAPI, OpenSkyAPI
from src.file_saver import JSONSaver
from src.utils import (
    filter_by_origin_country,
    format_airplanes,
    get_top_by_altitude,
    get_top_by_velocity,
)


def get_positive_int(message: str, default: int = 10) -> int:
    raw_value = input(message).strip()
    if not raw_value:
        return default
    try:
        value = int(raw_value)
    except ValueError:
        return default
    return value if value > 0 else default


def run_user_interaction() -> None:
    print("Трекер самолётов")
    country = input("Введите страну для поиска самолётов: ").strip()

    if not country:
        print("Страна не указана.")
        return

    nominatim = NominatimAPI()
    opensky = OpenSkyAPI()
    saver = JSONSaver()

    try:
        bounds = nominatim.get_bounding_box(country)
        airplanes = opensky.get_airplanes(*bounds)
    except Exception as error:
        print(f"Ошибка получения данных: {error}")
        return

    saver.add_airplanes(airplanes)
    print(f"Найдено самолётов: {len(airplanes)}")

    while True:
        print("\nВыберите действие:")
        print("1 — показать топ самолётов по высоте")
        print("2 — показать топ самолётов по скорости")
        print("3 — отфильтровать по стране регистрации")
        print("4 — показать сохранённые самолёты")
        print("0 — выйти")

        command = input("Ваш выбор: ").strip()

        if command == "1":
            limit = get_positive_int("Сколько самолётов показать? ")
            print(format_airplanes(get_top_by_altitude(airplanes, limit)))
        elif command == "2":
            limit = get_positive_int("Сколько самолётов показать? ")
            print(format_airplanes(get_top_by_velocity(airplanes, limit)))
        elif command == "3":
            origin_country = input("Введите страну регистрации: ").strip()
            print(
                format_airplanes(
                    filter_by_origin_country(airplanes, origin_country)
                )
            )
        elif command == "4":
            print(format_airplanes(saver.get_airplanes()))
        elif command == "0":
            print("Работа завершена.")
            break
        else:
            print("Неизвестная команда.")
