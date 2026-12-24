"""Recognise a command that asks for PMAXTP, which Retman does not offer (ADR-035).

Code decides it, before any question to the model: with no PMAXTP operation in the
list, the model could take the nearest one, a station series or a hyetograph.
"""

import re

from retman.extractors.coordinates import extract_point
from retman.extractors.probability import extract_probability
from retman.extractors.text import fold

# The atlas by its name, and its grid cell, which nothing else in Retman has
_NAMED = re.compile(
    r"p\s?max\s?-?tp"
    r"|\bind_?[xy]\b"
    r"|\bkomm?or(?:k|c)\w*(?:\s+(?:siatki|nr|numer\w*|o|indeks\w*))*"
    r"\s+\d+\s*(?:/|-|i)\s*\d+"
)
_MAXIMUM = re.compile(
    r"\bopad\w*\s+(?:maksymaln|prawdopodobn)|\bmaksymaln\w*\s+opad|\bmaksim\w*\s+opad"
)
_RAIN = re.compile(r"\b(?:opad|deszcz)")
# Rainfall of a station, or a depth the user gives to a computation
_OTHER = re.compile(
    r"\bstacj|\bposterun|\bdobow|\bmiesieczn|\bhietogram|\bhydrogram|\bprzeplyw"
    r"|\d\s*mm\b"
)


def asks_for_pmaxtp(text: str) -> bool:
    """Tell whether a command asks for the PMAXTP maximum precipitation.

    It names the atlas or a cell of its grid, asks for maximum precipitation, or for
    the rain of a probability at a point; the maximum of a station's series and the
    given depth of a design rain are not it.

    Examples
    --------
    >>> asks_for_pmaxtp("Opady maksymalne dla punktu 52.23, 21.01 metodą POT")
    True
    >>> asks_for_pmaxtp("Pobierz maksymalne opady dobowe ze stacji Poznań")
    False
    """
    folded = fold(text)
    if _NAMED.search(folded):
        return True
    if _OTHER.search(folded) or not _RAIN.search(folded):
        return False
    return bool(
        _MAXIMUM.search(folded) or (extract_point(text) and extract_probability(text))
    )
