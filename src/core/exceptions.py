
class FrameworkException(Exception):
    """Base exception for the automation framework."""


class ConfigurationError(FrameworkException):
    """Raised when framework configuration is invalid."""


class BrowserInitializationError(FrameworkException):
    """Raised when browser initialization fails."""


class APIRequestError(FrameworkException):
    """Raised when an API request fails."""


class TestDataError(FrameworkException):
    """Raised when test data is missing or invalid."""


class AuthenticationError(FrameworkException):
    """Raised when authentication fails."""


class ElementNotFoundError(FrameworkException):
    """Raised when a required UI element cannot be found."""


class FrameworkTimeoutError(FrameworkException):
    """Raised when a framework operation exceeds its timeout."""
