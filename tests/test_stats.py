from text_stats import (
    average_word_length,
    char_count,
    line_count,
    longest_word,
    word_count,
)


def test_word_count():
    assert word_count("one two threee") == 3


def test_word_count_empty():
    assert word_count("") == 0


def test_line_count():
    assert line_count("a\nb\nc") == 3


def test_line_count_empty():
    assert line_count("") == 0


def test_longest_word():
    assert longest_word("a bbb cc") == "bbb"

def test_char_count():
    assert char_count("hello") == 5


def test_average_word_length():
    assert average_word_length("ab cd") == 2.0
