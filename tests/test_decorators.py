import pytest

from src.decorators import log


def test_log_console_success(capsys: pytest.CaptureFixture[str]) -> None:
    """Тест успешного выполнения с выводом в консоль."""

    @log()
    def add(x: int, y: int) -> int:
        return x + y

    result = add(1, 2)
    captured = capsys.readouterr()

    assert result == 3
    assert captured.out.strip() == "add ok"


def test_log_console_error(capsys: pytest.CaptureFixture[str]) -> None:
    """Тест перехвата ошибки с выводом в консоль."""

    @log()
    def divide(x: int, y: int) -> float:
        return x / y

    with pytest.raises(ZeroDivisionError):
        divide(1, 0)

    captured = capsys.readouterr()
    assert captured.out.strip() == "divide error: ZeroDivisionError. Inputs: (1, 0), {}"


def test_log_file_success(tmp_path) -> None:
    """Тест успешного выполнения с записью в файл."""
    log_file = tmp_path / "mylog.txt"

    @log(filename=str(log_file))
    def multiply(x: int, y: int) -> int:
        return x * y

    result = multiply(3, 4)

    assert result == 12
    assert log_file.read_text(encoding="utf-8").strip() == "multiply ok"


def test_log_file_error(tmp_path) -> None:
    """Тест перехвата ошибки с записью в файл."""
    log_file = tmp_path / "mylog.txt"

    @log(filename=str(log_file))
    def fail_func(a: str, b: int = 10) -> None:
        raise ValueError("Invalid value")

    with pytest.raises(ValueError):
        fail_func("test", b=20)

    expected = "fail_func error: ValueError. Inputs: ('test',), {'b': 20}"
    assert log_file.read_text(encoding="utf-8").strip() == expected
