
from rest_framework import status
from rest_framework.exceptions import APIException


class ApplicationException(APIException):

    status_code = status.HTTP_400_BAD_REQUEST

    default_detail = "An application error occurred."

    default_code = "application_error"

    def __init__(
        self,
        message=None,
        errors=None,
        status_code=None,
        code=None
    ):

        self.errors = errors or {}

        if status_code is not None:
            self.status_code = status_code

        super().__init__(
            detail=message or self.default_detail,
            code=code or self.default_code
        )