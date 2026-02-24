from __future__ import annotations
from app.exceptions import InvalidNumberError


def parse_float(text: str) -> float:
    try:  # EAFP
        return float(text)
    except (TypeError, ValueError) as exc:
        raise InvalidNumberError(f"Invalid number: {text}") from exc


def normalize_token(token: str) -> str:
    return token.strip().lower()
