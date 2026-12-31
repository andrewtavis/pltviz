"""
Gini Plot Tests
---------------
"""

import matplotlib.pyplot as plt
import pltviz
import pytest


def test_gini(monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)
    shares = [0.49, 0.59, 0.69, 0.79, 1.89, 2.55, 5.0, 10.0, 18.0, 60.0]
    _, coefficient = pltviz.gini(shares=shares)
    assert coefficient == pytest.approx(0.7173)
