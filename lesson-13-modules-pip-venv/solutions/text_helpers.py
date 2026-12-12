"""text_helpers - a small module for Exercise 2."""


def word_count(text: str) -> int:
    return len(text.split())


def shorten(text: str, limit: int = 30) -> str:
    return text if len(text) <= limit else text[:limit].rstrip() + "..."


if __name__ == "__main__":
    print("Self-test:", word_count("a b c"), shorten("x" * 40, 10))
