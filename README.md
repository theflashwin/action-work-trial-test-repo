# wordcount

A small Python utility library for text analysis.

## Functions

| Function | Description |
|---|---|
| `count_words(text)` | Number of words in text |
| `count_sentences(text)` | Number of sentences (split on `.` `!` `?`) |
| `count_chars(text, include_spaces)` | Character count, optionally excluding spaces |
| `average_word_length(text)` | Mean word length across all words |
| `most_common_word(text)` | Most frequently occurring word (case-insensitive) |
| `summarize(text)` | Dict of all stats at once |

## Usage

```python
from wordcount import summarize

text = "The quick brown fox jumps over the lazy dog."
print(summarize(text))
# {
#   'words': 9,
#   'sentences': 1,
#   'chars': 44,
#   'chars_no_spaces': 36,
#   'avg_word_length': 3.89,
#   'most_common_word': 'the'
# }
```

## Known issues

- `average_word_length("")` raises `ZeroDivisionError` on empty input
- `most_common_word("")` raises `ValueError` on empty input

## Running tests

```bash
pip install pytest
pytest
```
