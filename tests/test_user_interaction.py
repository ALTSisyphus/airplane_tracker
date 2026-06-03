from unittest.mock import patch

from src.user_interaction import get_positive_int, run_user_interaction


def test_get_positive_int_valid():
    with patch("builtins.input", return_value="5"):
        assert get_positive_int("Введите число: ") == 5


def test_get_positive_int_empty_returns_default():
    with patch("builtins.input", return_value=""):
        assert get_positive_int("Введите число: ", default=7) == 7


def test_get_positive_int_invalid_returns_default():
    with patch("builtins.input", return_value="abc"):
        assert get_positive_int("Введите число: ", default=7) == 7


def test_get_positive_int_negative_returns_default():
    with patch("builtins.input", return_value="-1"):
        assert get_positive_int("Введите число: ", default=7) == 7


def test_run_user_interaction_without_country(capsys):
    with patch("builtins.input", return_value=""):
        run_user_interaction()

    captured = capsys.readouterr()
    assert "Страна не указана" in captured.out
