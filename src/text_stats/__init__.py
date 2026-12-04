def word_count(text):
    return len(text.split())


def line_count(text):
    if not text:
        return 0
    return len(text.splitlines())


def longest_word(text):
    words = text.split()
    if not words:
      return ""
    return max(words, key=len)
    

def char_count(text):
    return len(text)
    

def average_word_length(text):
    words = text.split()
    if not words:
        return 0.0
    return sum(len(w) for w in words) / len(words)
