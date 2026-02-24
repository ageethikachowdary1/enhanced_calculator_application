import os
import pytest
from app.calculator_config import CalculatorConfig
from app.exceptions import ConfigError

def test_config_load_defaults(monkeypatch):
    monkeypatch.delenv("CALC_HISTORY_FILE", raising=False)
    monkeypatch.delenv("CALC_AUTO_SAVE", raising=False)
    c = CalculatorConfig.load()
    assert c.history_file == "calc_history.csv"
    assert c.auto_save is True

def test_config_invalid_bool(monkeypatch):
    monkeypatch.setenv("CALC_AUTO_SAVE", "maybe")
    with pytest.raises(ConfigError):
        CalculatorConfig.load()

def test_config_empty_file(monkeypatch):
    monkeypatch.setenv("CALC_HISTORY_FILE", "   ")
    with pytest.raises(ConfigError):
        CalculatorConfig.load()

def test_config_bool_false(monkeypatch):
    monkeypatch.setenv("CALC_AUTO_SAVE", "false")
    monkeypatch.setenv("CALC_HISTORY_FILE", "x.csv")
    c = CalculatorConfig.load()
    assert c.auto_save is False

def test_config_bool_false(monkeypatch):
    monkeypatch.setenv("CALC_AUTO_SAVE", "false")
    monkeypatch.setenv("CALC_HISTORY_FILE", "x.csv")
    c = CalculatorConfig.load()
    assert c.auto_save is False
