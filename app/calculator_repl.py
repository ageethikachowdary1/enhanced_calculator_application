from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol, Callable

from app.calculation import Calculation
from app.calculator_config import CalculatorConfig
from app.calculator_memento import MementoManager
from app.exceptions import CalculatorError
from app.history import History
from app.input_validators import parse_float, normalize_token
from app.operations import OperationFactory, DefaultStrategy


class Observer(Protocol):
    def on_calculation(self, calc: Calculation) -> None: ...


@dataclass
class AutoSaveObserver:
    history: History
    path: str

    def on_calculation(self, calc: Calculation) -> None:
        self.history.save_csv(self.path)


class Calculator:
    """Facade: hides factory, strategy, history, observers, memento."""
    def __init__(self, config: CalculatorConfig) -> None:
        self.config = config
        self.factory = OperationFactory()
        self.strategy = DefaultStrategy()
        self.history = History()
        self.mementos = MementoManager()
        self.observers: list[Observer] = []

        # Load existing history if present
        try:
            self.history.load_csv(self.config.history_file)
        except Exception:
            pass

        if self.config.auto_save:
            self.observers.append(AutoSaveObserver(self.history, self.config.history_file))

    def notify(self, calc: Calculation) -> None:
        for obs in self.observers:
            obs.on_calculation(calc)

    def calculate(self, token: str, a: float, b: float) -> float:
        self.mementos.snapshot(self.history.df)
        op = self.factory.get(token)
        result = self.strategy.execute(op, a, b)
        c = Calculation(a=a, op=token, b=b, result=result)
        self.history.add(c)
        self.notify(c)
        return result

    def undo(self) -> bool:
        if not self.mementos.can_undo():
            return False
        self.history.df = self.mementos.undo(self.history.df)
        return True

    def redo(self) -> bool:
        if not self.mementos.can_redo():
            return False
        self.history.df = self.mementos.redo(self.history.df)
        return True

    def clear(self) -> None:
        self.mementos.snapshot(self.history.df)
        self.history.clear()


def _help_text() -> str:
    return (
        "Commands:\n"
        "  help    - show this message\n"
        "  history - show history\n"
        "  clear   - clear history\n"
        "  undo    - undo last change\n"
        "  redo    - redo last undone change\n"
        "  save    - save history to CSV\n"
        "  load    - load history from CSV\n"
        "  exit    - quit\n"
        "Operations: +, -, *, /, ^, root\n"
    )


def run_repl(
    calc: Calculator,
    input_fn: Callable[[str], str] = input,
    print_fn: Callable[[str], None] = print,
) -> None:
    print_fn("Calculator started. Type 'help' for commands.")

    while True:
        token = normalize_token(input_fn("Operation (+, -, *, /, ^, root) or command: "))

        if token == "exit":
            print_fn("Goodbye!")
            return

        if token == "help":
            print_fn(_help_text())
            continue

        if token == "history":
            print_fn(calc.history.to_string())
            continue

        if token == "clear":
            calc.clear()
            print_fn("History cleared.")
            continue

        if token == "undo":
            print_fn("Undo successful." if calc.undo() else "Nothing to undo.")
            continue

        if token == "redo":
            print_fn("Redo successful." if calc.redo() else "Nothing to redo.")
            continue

        if token == "save":
            calc.history.save_csv(calc.config.history_file)
            print_fn("Saved.")
            continue

        if token == "load":
            try:
                calc.history.load_csv(calc.config.history_file)
                print_fn("Loaded.")
            except Exception as exc:
                print_fn(f"Error: {exc}")
            continue

        try:
            a = parse_float(input_fn("First number: "))
            b = parse_float(input_fn("Second number: "))
            result = calc.calculate(token, a, b)
            print_fn(f"Result: {result}")
        except CalculatorError as exc:
            print_fn(f"Error: {exc}")


def main() -> None:  # pragma: no cover
    config = CalculatorConfig.load()
    calc = Calculator(config)
    run_repl(calc)


if __name__ == "__main__":  # pragma: no cover
    main()
