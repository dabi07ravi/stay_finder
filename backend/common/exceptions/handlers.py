
from rest_framework.views import exception_handler as drf_exception_handler

from .exceptions import ApplicationException

from rest_framework.exceptions import ValidationError


def custom_exception_handler(exc, context):

    # Let DRF process the exception first
    response = drf_exception_handler(exc, context)

    # Unknown exceptions are handled by Django's normal
    # server error handling (HTTP 500).
    if response is None:
        return None

    # Default response values
    message = "An error occurred."
    errors = {}

    # Handle our custom application exceptions
    if isinstance(exc, ApplicationException):

        message = str(exc.detail)

        errors = exc.errors or {}

    # Handle serializer validation errors
    elif isinstance(exc, ValidationError):

        message = "Validation failed."

        errors = response.data

    # Handle other DRF exceptions
    else:

        detail = response.data.get("detail") if isinstance(
            response.data, dict
        ) else None

        if detail is not None:

            message = str(detail)

        else:

            message = "Request could not be processed."

            errors = response.data

    # Standardized response
    response.data = {
        "success": False,
        "message": message,
        "errors": errors,
        "status": response.status_code
    }

    return response
