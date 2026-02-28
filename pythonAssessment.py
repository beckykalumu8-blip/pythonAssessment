import re
from collections import Counter
from typing import Optional


def count_specific_word(text: str, word: str) -> int:
    if not word:
        return 0
    return len(re.findall(rf"\b{re.escape(word)}\b", text, re.IGNORECASE))


def identify_most_common_word(text: str) -> Optional[str]:
    words = re.findall(r"\b\w+\b", text.lower())
    return Counter(words).most_common(1)[0][0] if words else None


def calculate_average_word_length(text: str) -> float:
    words = re.findall(r"\b\w+\b", text)
    return sum(map(len, words)) / len(words) if words else 0.0


def count_paragraphs(text: str) -> int:
    parts = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    return len(parts) if parts else 1


def count_sentences(text: str) -> int:
    return len(re.findall(r"[.!?]", text)) if text else 1


def main() -> None:
    try:
        with open("news_article.txt", "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        text = (
            "Artificial intelligence is transforming the world.\n"
            "It impacts healthcare and finance!\n\n"
            "Deep learning drives breakthroughs.\n"
        )

    print("\n" + "=" * 40)
    print("TEXT ANALYSIS RESULTS")
    print("=" * 40)

    print("Count of 'the':", count_specific_word(text, "the"))
    print("Most common word:", identify_most_common_word(text))
    print("Average word length:", f"{calculate_average_word_length(text):.2f}")
    print("Paragraphs:", count_paragraphs(text))
    print("Sentences:", count_sentences(text))


if __name__ == "__main__":
    main()