from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class Calculation:
    a: float
    op: str
    b: float
    result: float

    def to_row(self) -> dict:
        return {"a": self.a, "op": self.op, "b": self.b, "result": self.result}
