"""Application-specific exceptions."""


class HNCLIError(Exception):
    """Base error for user-facing CLI failures."""


class APIError(HNCLIError):
    """Raised when the Hacker News API request fails."""


class NotFoundError(HNCLIError):
    """Raised when a requested API resource does not exist."""


class ValidationError(HNCLIError):
    """Raised when CLI input is invalid."""
