import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

from fgc.corrector import Corrector


class BarthezCorrector(Corrector):
    """Corrector based on a BARThez seq2seq model."""

    def __init__(self, model_name: str = "moussaKam/barthez"):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
        self.model.eval()

    def correct(self, sentence: str) -> str:
        inputs = self.tokenizer(sentence, return_tensors="pt")
        with torch.no_grad():
            output_ids = self.model.generate(**inputs, max_new_tokens=64)
        return self.tokenizer.decode(output_ids[0], skip_special_tokens=True)