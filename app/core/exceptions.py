"""Custom exception classes for the application."""


class AppException(Exception):
    """Base application exception.

    All custom exceptions should inherit from this class.
    """

    def __init__(self, message: str, status_code: int = 500) -> None:
        """Initialize the exception.

        Args:
            message: Human-readable error message.
            status_code: HTTP status code for the response.
        """
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class NotFoundError(AppException):
    """Exception raised when a resource is not found."""

    def __init__(self, resource: str, id: str) -> None:
        """Initialize the not found error.

        Args:
            resource: Name of the resource type (e.g., "Lesson", "Expression").
            id: The ID that was not found.
        """
        super().__init__(f"{resource} not found: {id}", 404)
        self.resource = resource
        self.id = id


class ValidationError(AppException):
    """Exception raised when validation fails."""

    def __init__(self, message: str, field: str | None = None) -> None:
        """Initialize the validation error.

        Args:
            message: Description of the validation failure.
            field: Optional field name that failed validation.
        """
        super().__init__(message, 400)
        self.field = field


class ExternalServiceError(AppException):
    """Exception raised when an external service call fails."""

    def __init__(self, service: str, message: str) -> None:
        """Initialize the external service error.

        Args:
            service: Name of the external service (e.g., "Gemini", "Supabase").
            message: Description of the error.
        """
        super().__init__(f"{service} service error: {message}", 502)
        self.service = service


class AuthenticationError(AppException):
    """Exception raised when authentication fails."""

    def __init__(self, message: str = "Authentication required") -> None:
        """Initialize the authentication error.

        Args:
            message: Description of the authentication failure.
        """
        super().__init__(message, 401)


class AuthorizationError(AppException):
    """Exception raised when authorization fails."""

    def __init__(self, message: str = "Permission denied") -> None:
        """Initialize the authorization error.

        Args:
            message: Description of the authorization failure.
        """
        super().__init__(message, 403)


class ConflictError(AppException):
    """Exception raised when there is a resource conflict."""

    def __init__(self, message: str) -> None:
        """Initialize the conflict error.

        Args:
            message: Description of the conflict.
        """
        super().__init__(message, 409)


class RateLimitError(AppException):
    """Exception raised when rate limit is exceeded."""

    def __init__(self, message: str = "Rate limit exceeded") -> None:
        """Initialize the rate limit error.

        Args:
            message: Description of the rate limit.
        """
        super().__init__(message, 429)
