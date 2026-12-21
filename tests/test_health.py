from src.health import get_code

def test_ok() -> None:
    assert get_code() == 200
