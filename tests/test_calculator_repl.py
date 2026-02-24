from app.calculator_repl import Calculator, run_repl
from app.calculator_config import CalculatorConfig


def run_with(inputs_list, calc):
    inputs = iter(inputs_list)
    outputs = []
    run_repl(calc, input_fn=lambda _: next(inputs), print_fn=outputs.append)
    return "\n".join(outputs)


def test_repl_help_and_exit(tmp_path):
    histfile = tmp_path / "h.csv"
    calc = Calculator(CalculatorConfig(history_file=str(histfile), auto_save=False))
    joined = run_with(["help", "exit"], calc)
    assert "Commands:" in joined
    assert "Goodbye!" in joined


def test_repl_clear_history(tmp_path):
    histfile = tmp_path / "h.csv"
    calc = Calculator(CalculatorConfig(history_file=str(histfile), auto_save=False))
    joined = run_with(["+", "2", "3", "clear", "history", "exit"], calc)
    assert "Result: 5.0" in joined
    assert "History cleared." in joined
    assert "No history." in joined


def test_repl_undo_redo_paths(tmp_path):
    histfile = tmp_path / "h.csv"
    calc = Calculator(CalculatorConfig(history_file=str(histfile), auto_save=False))
    joined = run_with(["undo", "+", "2", "3", "undo", "redo", "exit"], calc)
    assert "Nothing to undo." in joined
    assert "Result: 5.0" in joined
    assert "Undo successful." in joined
    assert "Redo successful." in joined


def test_repl_save_and_load_success(tmp_path):
    histfile = tmp_path / "h.csv"
    calc = Calculator(CalculatorConfig(history_file=str(histfile), auto_save=False))
    joined = run_with(["+", "2", "3", "save", "load", "exit"], calc)
    assert "Result: 5.0" in joined
    assert "Saved." in joined
    assert "Loaded." in joined
    assert "Goodbye!" in joined


def test_repl_load_missing_file(tmp_path):
    histfile = tmp_path / "missing.csv"
    calc = Calculator(CalculatorConfig(history_file=str(histfile), auto_save=False))
    joined = run_with(["load", "exit"], calc)
    assert "Error:" in joined
    assert "Goodbye!" in joined


def test_repl_invalid_number(tmp_path):
    histfile = tmp_path / "h.csv"
    calc = Calculator(CalculatorConfig(history_file=str(histfile), auto_save=False))
    joined = run_with(["+", "abc", "exit"], calc)
    assert "Error:" in joined
    assert "Goodbye!" in joined


def test_repl_invalid_operation(tmp_path):
    histfile = tmp_path / "h.csv"
    calc = Calculator(CalculatorConfig(history_file=str(histfile), auto_save=False))
    joined = run_with(["badop", "2", "3", "exit"], calc)
    assert "Error:" in joined
    assert "Goodbye!" in joined


def test_repl_division_by_zero(tmp_path):
    histfile = tmp_path / "h.csv"
    calc = Calculator(CalculatorConfig(history_file=str(histfile), auto_save=False))
    joined = run_with(["/", "10", "0", "exit"], calc)
    assert "Error:" in joined
    assert "Goodbye!" in joined

def test_calculator_loads_existing_history_on_start(tmp_path):
    # Create a valid history file first
    histfile = tmp_path / "h.csv"
    histfile.write_text("a,op,b,result\n2,+,3,5\n")

    calc = Calculator(CalculatorConfig(history_file=str(histfile), auto_save=False))
    # If load worked, history should not be empty
    assert calc.history.df.empty is False


def test_repl_redo_when_nothing_to_redo(tmp_path):
    histfile = tmp_path / "h.csv"
    calc = Calculator(CalculatorConfig(history_file=str(histfile), auto_save=False))
    joined = run_with(["redo", "exit"], calc)
    assert "Nothing to redo." in joined
    assert "Goodbye!" in joined


def test_repl_autosave_creates_history_file(tmp_path):
    histfile = tmp_path / "autosave.csv"
    calc = Calculator(CalculatorConfig(history_file=str(histfile), auto_save=True))

    joined = run_with(["+", "2", "3", "exit"], calc)
    assert "Result: 5.0" in joined
    # autosave should write the file
    assert histfile.exists()
