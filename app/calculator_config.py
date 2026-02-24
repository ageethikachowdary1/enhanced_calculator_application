from __future__ import annotations
import os
from dataclasses import dataclass
from dotenv import load_dotenv
from app.exceptions import ConfigError


def _parse_bool(val: str) -> bool:
    v = val.strip().lower()
    if v in {"true", "1", "yes", "y"}:
        return True
    if v in {"false", "0", "no", "n"}:
        return False
    raise ConfigError(f"Invalid boolean value: {val}")


@dataclass(frozen=True)
class CalculatorConfig:
    history_file: str
    auto_save: bool

    @classmethod
    def load(cls) -> "CalculatorConfig":
        load_dotenv()
        history_file = os.getenv("CALC_HISTORY_FILE", "calc_history.csv").strip()
        if not history_file:
            raise ConfigError("CALC_HISTORY_FILE cannot be empty")

        auto_save_str = os.getenv("CALC_AUTO_SAVE", "true")
        auto_save = _parse_bool(auto_save_str)

        return cls(history_file=history_file, auto_save=auto_save)
