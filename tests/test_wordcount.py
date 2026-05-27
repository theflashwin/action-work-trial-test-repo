import pytest
from wordcount import (
    count_words,
    count_sentences,
    count_chars,
    average_word_length,
    most_common_word,
    summarize,
)


def test_count_words_basic():
    assert count_words("hello world") == 2


def test_count_words_empty():
    assert count_words("") == 0


def test_count_sentences_basic():
    assert count_sentences("Hello. World.") == 2


def test_count_sentences_mixed():
    assert count_sentences("Really? Yes! Okay.") == 3


def test_count_chars_with_spaces():
    assert count_chars("hi there") == 8


def test_count_chars_no_spaces():
    assert count_chars("hi there", include_spaces=False) == 7


def test_average_word_length():
    assert average_word_length("cat dog") == 3.0


def test_average_word_length_empty():
    # Fixed: now returns 0.0 instead of raising ZeroDivisionError
    assert average_word_length("") == 0.0


def test_average_word_length_none():
    # Fixed: now handles None input and returns 0.0
    assert average_word_length(None) == 0.0


def test_most_common_word():
    assert most_common_word("the cat sat on the mat") == "the"


def test_summarize_basic():
    result = summarize("The cat sat.")
    assert result["words"] == 3
    assert result["sentences"] == 1
