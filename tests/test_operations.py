import pytest
from app.operations import OperationFactory, DefaultStrategy
from app.exceptions import DivisionByZeroError, InvalidOperationError, InvalidRootError


def test_factory_and_strategy_add():
    f = OperationFactory()
    strat = DefaultStrategy()
    op = f.get("+")
    assert strat.execute(op, 1.0, 2.0) == 3.0


@pytest.mark.parametrize("token,a,b,expected", [
    ("-", 5, 2, 3),
    ("*", 3, 4, 12),
    ("/", 8, 2, 4),
    ("^", 2, 3, 8),
])
def test_operations_ok(token, a, b, expected):
    f = OperationFactory()
    op = f.get(token)
    assert op.run(float(a), float(b)) == float(expected)


def test_divide_by_zero():
    f = OperationFactory()
    op = f.get("/")
    with pytest.raises(DivisionByZeroError):
        op.run(1.0, 0.0)


def test_invalid_operation():
    f = OperationFactory()
    with pytest.raises(InvalidOperationError):
        f.get("badop")


def test_root_invalid_degree_zero():
    f = OperationFactory()
    op = f.get("root")
    with pytest.raises(InvalidRootError):
        op.run(9.0, 0.0)


def test_root_even_negative():
    f = OperationFactory()
    op = f.get("root")
    with pytest.raises(InvalidRootError):
        op.run(-9.0, 2.0)


def test_root_negative_non_integer_degree():
    f = OperationFactory()
    op = f.get("root")
    with pytest.raises(InvalidRootError):
        op.run(-8.0, 3.5)


def test_root_ok_odd_negative():
    f = OperationFactory()
    op = f.get("root")
    r = op.run(-8.0, 3.0)
    assert round(r, 6) == -2.0

def test_root_even_negative_raises():
    f = OperationFactory()
    op = f.get("root")
    with pytest.raises(InvalidRootError):
        op.run(-8.0, 2.0)

def test_root_positive_path():
    f = OperationFactory()
    op = f.get("root")
    r = op.run(9.0, 2.0)
    assert round(r, 6) == 3.0
