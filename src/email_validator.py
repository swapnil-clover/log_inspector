import re

EMAIL_REGEX = re.compile(r"^[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}$")


def is_valid_email(email: str) -> bool:
    """Return True if email is syntactically valid."""
    if not isinstance(email, str):
        return False

    return bool(EMAIL_REGEX.match(email.strip()))

def myself():
    return "This is from om chaudhari"
