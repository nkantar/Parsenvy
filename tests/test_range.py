import pytest
from _pytest.monkeypatch import MonkeyPatch

import parsenvy


def test_range_missing(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.delenv("BOUNDS", raising=False)
    assert parsenvy.range("BOUNDS") is None
    assert parsenvy.range("BOUNDS", range(5)) == range(5)


def test_range_empty(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv("BOUNDS", "")
    assert parsenvy.range("BOUNDS", range(5)) == range(5)


@pytest.mark.parametrize(
    "value, expected",
    [("13,42", range(13, 42)), ("-2, 3", range(-2, 3)), ("5,2", range(5, 2))],
)
def test_range_bounds(monkeypatch: MonkeyPatch, value: str, expected: range) -> None:
    monkeypatch.setenv("BOUNDS", value)
    assert parsenvy.range("BOUNDS", range(5)) == expected


@pytest.mark.parametrize("value", ["1", "1,2,3", ",2", "1,", "one,2", "1,2.5"])
def test_range_invalid(monkeypatch: MonkeyPatch, value: str) -> None:
    monkeypatch.setenv("BOUNDS", value)
    with pytest.raises(TypeError):
        parsenvy.range("BOUNDS", range(5))
