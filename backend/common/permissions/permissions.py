from rest_framework.permissions import BasePermission


class IsGuest(BasePermission):

    message = "Only guests can access this resource."

    def has_permission(self, request, view):

        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == "GUEST"
        )


class IsHost(BasePermission):

    message = "Only hosts can access this resource."

    def has_permission(self, request, view):

        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == "HOST"
        )




class IsAdmin(BasePermission):

    message = "Only administrators can access this resource."

    def has_permission(self, request, view):

        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )