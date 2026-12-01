import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Example:
    """One pair: an incorrect sentence and its correction."""
    source: str
    target: str


def load_examples(path: Path) -> list[Example]:
    """Read a JSONL file and return its list of examples."""
    examples = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                record = json.loads(line)
                examples.append(Example(record["source"], record["target"]))
    return examples