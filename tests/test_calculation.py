from app.calculation import Calculation

def test_calculation_to_row():
    c = Calculation(1.0, "+", 2.0, 3.0)
    assert c.to_row() == {"a": 1.0, "op": "+", "b": 2.0, "result": 3.0}
