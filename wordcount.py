"""
wordcount — simple text analysis utilities.
"""

import re


def count_words(text: str) -> int:
    """Return the number of words in text."""
    return len(text.split())


def count_sentences(text: str) -> int:
    """Return the number of sentences (split on . ! ?)."""
    sentences = re.split(r"[.!?]+", text)
    return len([s for s in sentences if s.strip()])


def count_chars(text: str, include_spaces: bool = True) -> int:
    """Return character count, optionally excluding spaces."""
    if include_spaces:
        return len(text)
    return len(text.replace(" ", ""))


def average_word_length(text: str) -> float:
    """Return the average length of words in text.
    
    Returns 0.0 if text is None or contains no words.
    """
    if text is None:
        return 0.0
    words = text.split()
    if len(words) == 0:
        return 0.0
    return sum(len(w) for w in words) / len(words)


def most_common_word(text: str) -> str:
    """Return the most frequently occurring word (case-insensitive)."""
    words = re.findall(r"[a-z]+", text.lower())
    freq: dict[str, int] = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return max(freq, key=lambda k: freq[k])


def summarize(text: str) -> dict:
    """Return a dict summary of text statistics."""
    return {
        "words": count_words(text),
        "sentences": count_sentences(text),
        "chars": count_chars(text),
        "chars_no_spaces": count_chars(text, include_spaces=False),
        "avg_word_length": round(average_word_length(text), 2),
        "most_common_word": most_common_word(text),
    }
