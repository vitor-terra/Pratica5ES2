import pytest
from calc import calc

def test_add(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda: "3 + 8")
    assert calc() == 11

def test_sub(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda: "3 - 8")
    assert calc() == -5

def test_mult(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda: "3 * 8")
    assert calc() == 24

def test_div(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda: "3 / 8")
    assert calc() == 0.375

def test_exp(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda: "3 ^ 8")
    assert calc() == 6561

def test_error(monkeypatch):
    with pytest.raises(Exception):
        monkeypatch.setattr("builtins.input", lambda: "abrabra")
        calc()
