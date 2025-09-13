def detect_language(text: str) -> str:
    """Mock function that detects the language of a given text.

    Args:
        text (str): The input text.

    Returns:
        str: The detected language code.
    """
    if any(word in text.lower() for word in ["bonjour", "merci", "salut"]):
        return "fr"
    return "en"
