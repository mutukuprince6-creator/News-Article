import re
from collections import Counter
from typing import List, Optional


def _extract_words(text: str) -> List[str]:
    """Extract normalized words from text, excluding punctuation and special characters."""
    raw_tokens = re.findall(r"[A-Za-z0-9']+", text.lower())
    words = [re.sub(r"[^a-z0-9]", "", token) for token in raw_tokens]
    return [word for word in words if word]


def count_specific_word(text: str, search_word: str) -> int:
    """Count whole-word occurrences of search_word in text, case-insensitive."""
    if not text or not search_word:
        return 0

    normalized_search = re.sub(r"[^a-z0-9]", "", search_word.lower())
    if not normalized_search:
        return 0

    return sum(1 for word in _extract_words(text) if word == normalized_search)


def identify_most_common_word(text: str) -> Optional[str]:
    """Return the most common normalized word in text, or None for empty input."""
    if not text or not text.strip():
        return None

    words = _extract_words(text)
    if not words:
        return None

    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text: str) -> float:
    """Return the average length of words in text, excluding punctuation."""
    if not text or not text.strip():
        return 0.0

    words = _extract_words(text)
    if not words:
        return 0.0

    total_length = sum(len(word) for word in words)
    return total_length / len(words)


def count_paragraphs(text: str) -> int:
    """Count paragraphs separated by one or more blank lines."""
    if text is None or text == "":
        return 1

    stripped_text = text.strip()
    if not stripped_text:
        return 1

    paragraphs = [paragraph for paragraph in re.split(r"\n\s*\n+", stripped_text) if paragraph.strip()]
    return len(paragraphs)


def count_sentences(text: str) -> int:
    """Count sentences defined by ., !, and ? punctuation marks."""
    if text is None or text == "":
        return 1

    stripped_text = text.strip()
    if not stripped_text:
        return 1

    sentences = [segment for segment in re.split(r"[.!?]+", stripped_text) if segment.strip()]
    return len(sentences) if sentences else 1


def main() -> None:
    sample_text = """This is a sample article for testing the text analysis functions.

It contains multiple paragraphs and several sentences.
This makes it useful for checking paragraph and sentence counts.

The word Python appears more than once here, which helps test word counting."""

    search_word = "Python"
    print("Text Analysis Results")
    print("---------------------")
    print(f"Search word: '{search_word}'")
    print(f"Count of '{search_word}': {count_specific_word(sample_text, search_word)}")
    print(f"Most common word: {identify_most_common_word(sample_text)}")
    print(f"Average word length: {calculate_average_word_length(sample_text):.2f}")
    print(f"Paragraph count: {count_paragraphs(sample_text)}")
    print(f"Sentence count: {count_sentences(sample_text)}")


if __name__ == "__main__":
    main()
