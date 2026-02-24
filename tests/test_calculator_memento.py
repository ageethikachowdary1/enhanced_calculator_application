import pandas as pd
from app.calculator_memento import MementoManager

def test_memento_undo_redo():
    mgr = MementoManager()
    df1 = pd.DataFrame([{"a": 1, "op": "+", "b": 2, "result": 3}])
    df2 = pd.DataFrame([{"a": 5, "op": "*", "b": 2, "result": 10}])

    mgr.snapshot(df1)
    assert mgr.can_undo() is True
    restored = mgr.undo(df2)
    assert restored.equals(df1)
    assert mgr.can_redo() is True

    again = mgr.redo(df1)
    assert again.equals(df2)
