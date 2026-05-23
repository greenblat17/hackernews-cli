from hn_cli.errors import APIError, HNCLIError, NotFoundError, ValidationError


def test_exception_hierarchy():
    assert issubclass(APIError, HNCLIError)
    assert issubclass(NotFoundError, HNCLIError)
    assert issubclass(ValidationError, HNCLIError)


def test_not_found_message():
    error = NotFoundError("Hacker News item with ID 123456 was not found.")
    assert "123456" in str(error)


def test_validation_message():
    error = ValidationError("--limit must be a positive integer.")
    assert "limit" in str(error)
