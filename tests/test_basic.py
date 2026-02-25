"""Basic smoke tests."""

from __future__ import annotations


def test_import():
    import ledgerbahn
    assert ledgerbahn.__version__ == "0.1.0"
