from lingua_entropy import analyze, shannon, zipf_exponent
from collections import Counter


def test_shannon_of_constant_and_binary():
    assert shannon([]) == 0
    assert shannon(["a"] * 10) == 0
    assert abs(shannon(list("ababab")) - 1.0) < 1e-9


def test_analyze_keys_and_bounds():
    result = analyze("the quick brown fox jumps over the lazy dog")
    assert result["words"] == 9
    assert result["unique_words"] == 8
    assert result["char_entropy"] >= 0
    assert result["perplexity"] >= 1


def test_analyze_empty_text():
    result = analyze("")
    assert result["words"] == 0
    assert result["perplexity"] == 0


def test_zipf_exponent_of_flat_distribution():
    assert zipf_exponent(Counter({"a": 5, "b": 5})) == 0
