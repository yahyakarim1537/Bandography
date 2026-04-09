"""Input validation and answer checks."""


def normalize_text(text: str) -> str:
    """Normalize user-entered text for fair answer checking."""
    return " ".join(text.strip().split()).casefold()


def validate_answer(user_input: str, expected_answer: str) -> bool:
    """Return True when user answer matches expected answer."""
    return normalize_text(user_input) == normalize_text(expected_answer)