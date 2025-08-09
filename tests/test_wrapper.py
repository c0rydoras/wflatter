from __future__ import annotations

from typing import TYPE_CHECKING

from sage.all import load, matrix

if TYPE_CHECKING:
    from ..wflatter import flatter

load("wflatter/__init__.py")


def test_flatter():
    M = matrix(
        [
            [123, 456, 789],
            [-123, 654, 987],
            [123, 0, -1],
        ],
    )
    assert flatter(M).list() == [123, 0, -1, 0, -138, 202, 0, 198, 196]
