class CalculatorError(Exception):
    """Base calculator exception."""


class InvalidOperationError(CalculatorError):
    """Raised when an operation symbol/command is not supported."""


class InvalidNumberError(CalculatorError):
    """Raised when input cannot be converted to a float."""


class DivisionByZeroError(CalculatorError):
    """Raised when trying to divide by zero."""


class InvalidRootError(CalculatorError):
    """Raised when trying to take an invalid root (e.g., even root of negative)."""


class ConfigError(CalculatorError):
    """Raised when config values are invalid."""
