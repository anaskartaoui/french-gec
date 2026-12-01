from fgc.data import Example, load_examples


def test_load_examples(tmp_path):
    file = tmp_path / "sample.jsonl"
    file.write_text(
        '{"source": "Elle est allé.", "target": "Elle est allée."}\n',
        encoding="utf-8",
    )
    assert load_examples(file) == [Example("Elle est allé.", "Elle est allée.")]