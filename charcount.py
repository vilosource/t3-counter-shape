from collections import Counter


def count(text: str) -> dict[str, int]:
    if not isinstance(text, str):
        raise TypeError(f"Expected str, got {type(text).__name__}")
    return dict(Counter(text))