from src.email_validator import is_valid_email


def test_valid_email():
    assert is_valid_email("user@example.com") is True


def test_invalid_email_missing_at_symbol():
    assert is_valid_email("userexample.com") is False


def test_invalid_email_empty_string():
    assert is_valid_email("") is False


def test_invalid_email_non_string():
    assert is_valid_email(None) is False
