import pytest

from fgc.corrector import IdentityCorrector
from fgc.data import Example
from fgc.evaluate import exact_match


def test_exact_match_identity():
    examples = [
        Example("Elle est allé.", "Elle est allée."),  # identity gets this wrong
        Example("Il dort.", "Il dort."),                # identity gets this right
    ]
    assert exact_match(IdentityCorrector(), examples) == 0.5


def test_exact_match_empty_raises():
    with pytest.raises(ValueError):
        exact_match(IdentityCorrector(), [])