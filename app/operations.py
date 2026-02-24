from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Protocol
import math

from app.exceptions import DivisionByZeroError, InvalidOperationError, InvalidRootError


class Operation(Protocol):
    symbol: str
    def run(self, a: float, b: float) -> float: ...


@dataclass(frozen=True)
class Add:
    symbol: str = "+"
    def run(self, a: float, b: float) -> float:
        return a + b


@dataclass(frozen=True)
class Subtract:
    symbol: str = "-"
    def run(self, a: float, b: float) -> float:
        return a - b


@dataclass(frozen=True)
class Multiply:
    symbol: str = "*"
    def run(self, a: float, b: float) -> float:
        return a * b


@dataclass(frozen=True)
class Divide:
    symbol: str = "/"
    def run(self, a: float, b: float) -> float:
        # LBYL
        if b == 0:
            raise DivisionByZeroError("Cannot divide by zero")
        return a / b


@dataclass(frozen=True)
class Power:
    symbol: str = "^"
    def run(self, a: float, b: float) -> float:
        return a ** b


@dataclass(frozen=True)
class Root:
    symbol: str = "root"
    def run(self, a: float, b: float) -> float:
        # root(a, b) = b-th root of a
        if b == 0:
            raise InvalidRootError("Root degree cannot be zero")

        # If a is negative:
        # - even root -> invalid
        # - odd root -> real root is negative
        if a < 0:
            # b must be an odd integer
            if not float(b).is_integer():
                raise InvalidRootError("Root degree must be an integer for negative numbers")
            bi = int(b)
            if bi % 2 == 0:
                raise InvalidRootError("Even root of negative number is not supported")
            return - (abs(a) ** (1.0 / bi))

        return a ** (1.0 / b)


class OperationFactory:
    def __init__(self) -> None:
        self._ops: Dict[str, Operation] = {
            "+": Add(),
            "-": Subtract(),
            "*": Multiply(),
            "/": Divide(),
            "^": Power(),
            "root": Root(),
        }

    def get(self, token: str) -> Operation:
        if token not in self._ops:
            raise InvalidOperationError(f"Unsupported operation: {token}")
        return self._ops[token]


class DefaultStrategy:
    def execute(self, operation: Operation, a: float, b: float) -> float:
        return operation.run(a, b)
