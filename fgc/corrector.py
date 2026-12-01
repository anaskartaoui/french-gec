from abc import ABC, abstractmethod


class Corrector(ABC):
    """Takes a French sentence and returns its corrected version."""

    @abstractmethod
    def correct(self, sentence: str) -> str:
        ...


class IdentityCorrector(Corrector):
    """Baseline: returns the sentence unchanged."""

    def correct(self, sentence: str) -> str:
        return sentence