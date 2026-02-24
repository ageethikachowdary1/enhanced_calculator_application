from __future__ import annotations
from dataclasses import dataclass
import pandas as pd


@dataclass(frozen=True)
class CalculatorMemento:
    history_df: pd.DataFrame


class MementoManager:
    def __init__(self) -> None:
        self._undo_stack: list[CalculatorMemento] = []
        self._redo_stack: list[CalculatorMemento] = []

    def snapshot(self, df: pd.DataFrame) -> None:
        self._undo_stack.append(CalculatorMemento(df.copy(deep=True)))
        self._redo_stack.clear()

    def can_undo(self) -> bool:
        return len(self._undo_stack) > 0

    def can_redo(self) -> bool:
        return len(self._redo_stack) > 0

    def undo(self, current: pd.DataFrame) -> pd.DataFrame:
        m = self._undo_stack.pop()
        self._redo_stack.append(CalculatorMemento(current.copy(deep=True)))
        return m.history_df.copy(deep=True)

    def redo(self, current: pd.DataFrame) -> pd.DataFrame:
        m = self._redo_stack.pop()
        self._undo_stack.append(CalculatorMemento(current.copy(deep=True)))
        return m.history_df.copy(deep=True)
