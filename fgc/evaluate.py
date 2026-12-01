from pathlib import Path

from fgc.corrector import Corrector, IdentityCorrector
from fgc.data import Example, load_examples


def exact_match(corrector: Corrector, examples: list[Example]) -> float:
    """Fraction of examples where the output equals the target."""
    if not examples:
        raise ValueError("examples must not be empty")
    correct = sum(corrector.correct(ex.source) == ex.target for ex in examples)
    return correct / len(examples)


if __name__ == "__main__":
    from fgc.barthez import BarthezCorrector

    examples = load_examples(Path("data/dev.jsonl"))
    for corrector in [IdentityCorrector(), BarthezCorrector()]:
        print(corrector)
        score = exact_match(corrector, examples)
        print(f"{type(corrector).__name__} exact match: {score:.2f}")