import pandas as pd
from app.history import History
from app.calculation import Calculation

def test_history_add_and_string():
    h = History()
    assert h.to_string() == "No history."
    h.add(Calculation(1, "+", 2, 3))
    s = h.to_string()
    assert "1" in s and "+" in s and "3" in s

def test_history_clear():
    h = History()
    h.add(Calculation(1, "+", 2, 3))
    h.clear()
    assert h.to_string() == "No history."

def test_history_save_load(tmp_path):
    path = tmp_path / "hist.csv"
    h = History()
    h.add(Calculation(2, "*", 3, 6))
    h.save_csv(str(path))

    h2 = History()
    h2.load_csv(str(path))
    assert h2.df.iloc[0]["result"] == 6

def test_history_load_adds_missing_columns(tmp_path):
    path = tmp_path / "bad.csv"
    pd.DataFrame([{"a": 1, "op": "+", "b": 2}]).to_csv(path, index=False)  # missing result column

    h = History()
    h.load_csv(str(path))

    assert "result" in h.df.columns

import pandas as pd

def test_history_load_adds_missing_columns(tmp_path):
    path = tmp_path / "bad.csv"
    pd.DataFrame([{"a": 1, "op": "+", "b": 2}]).to_csv(path, index=False)  # no result column
    h = History()
    h.load_csv(str(path))
    assert "result" in h.df.columns
