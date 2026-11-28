# lingua-entropy

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

> Text information theory: Shannon entropy, unigram perplexity and Zipf exponent.

Part of [**Lingua Lab**](https://github.com/Sakibpedia/lingua-lab) — a family of small,
dependency-free analytical-linguistics libraries by [S M Nazmuz Sakib](https://github.com/Sakibpedia).

## Install

```bash
pip install -e .
```

No runtime dependencies — standard library only.

## Usage

```python
from lingua_entropy import analyze

stats = analyze("the quick brown fox jumps over the lazy dog")
print(stats["word_entropy"], stats["zipf_exponent"])
```

## Design notes

Entropy is computed over characters and words. Perplexity is the exponential of word entropy. The Zipf exponent is estimated by least-squares regression on log frequency versus log rank.

## Testing

```bash
pip install -e ".[dev]"
pytest
```

4 tests included.

## License

MIT © S M Nazmuz Sakib (2026).
