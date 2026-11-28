import math
import re
from collections import Counter

WORD = re.compile(r"[A-Za-z0-9]+")


def shannon(values: list[str]) -> float:
    """Compute Shannon entropy in bits for a sequence of symbols."""
    if not values:
        return 0.0
    counts = Counter(values)
    total = len(values)
    return -sum((count / total) * math.log2(count / total) for count in counts.values())


def zipf_exponent(counts: Counter[str]) -> float:
    """Estimate the exponent of a Zipfian rank-frequency distribution."""
    frequencies = sorted(counts.values(), reverse=True)
    if len(frequencies) < 2:
        return 0.0
    xs = [math.log(rank) for rank in range(1, len(frequencies) + 1)]
    ys = [math.log(value) for value in frequencies]
    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)
    denominator = sum((x - mean_x) ** 2 for x in xs)
    if denominator == 0:
        return 0.0
    slope = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys)) / denominator
    return round(-slope, 4)


def analyze(text: str) -> dict[str, float | int]:
    """Return information-theoretic statistics for a text."""
    words = [word.lower() for word in WORD.findall(text)]
    word_entropy = shannon(words)
    return {
        "characters": len(text),
        "words": len(words),
        "unique_words": len(set(words)),
        "char_entropy": round(shannon(list(text)), 4),
        "word_entropy": round(word_entropy, 4),
        "perplexity": round(math.exp(word_entropy), 4) if words else 0.0,
        "zipf_exponent": zipf_exponent(Counter(words)),
    }
