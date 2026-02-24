from __future__ import annotations
import pandas as pd
from app.calculation import Calculation


class History:
    def __init__(self) -> None:
        self.df = pd.DataFrame(columns=["a", "op", "b", "result"])

    def add(self, calc: Calculation) -> None:
        self.df = pd.concat([self.df, pd.DataFrame([calc.to_row()])], ignore_index=True)

    def clear(self) -> None:
        self.df = pd.DataFrame(columns=["a", "op", "b", "result"])

    def to_string(self) -> str:
        if self.df.empty:
            return "No history."
        return self.df.to_string(index=False)

    def save_csv(self, path: str) -> None:
        self.df.to_csv(path, index=False)

    def load_csv(self, path: str) -> None:
        self.df = pd.read_csv(path)
        # Ensure correct columns even if file is empty
        expected = ["a", "op", "b", "result"]
        for col in expected:
            if col not in self.df.columns:
                self.df[col] = None
        self.df = self.df[expected]
