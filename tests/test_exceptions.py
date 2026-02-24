from app.exceptions import CalculatorError, InvalidOperationError

def test_exceptions_are_exceptions():
    assert issubclass(InvalidOperationError, CalculatorError)
