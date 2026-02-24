import pytest
from app.input_validators import parse_float, normalize_token
from app.exceptions import InvalidNumberError

@pytest.mark.parametrize("text,expected", [
    ("1", 1.0),
    (" 2.5 ", 2.5),
    ("-3", -3.0),
])
def test_parse_float_ok(text, expected):
    assert parse_float(text) == expected

def test_parse_float_bad():
    with pytest.raises(InvalidNumberError):
        parse_float("abc")

def test_normalize_token():
    assert normalize_token("  HeLp ") == "help"
