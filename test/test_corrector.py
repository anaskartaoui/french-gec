from fgc.corrector import IdentityCorrector


def test_correct_sentence_is_unchanged():
    corrector = IdentityCorrector()
    sentence = "Les enfants aiment le football."
    assert corrector.correct(sentence) == sentence