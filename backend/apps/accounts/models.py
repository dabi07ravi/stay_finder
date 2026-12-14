
from django.contrib.auth.models import AbstractUser
from django.db import models

from .managers import UserManager


class User(AbstractUser):

    class Role(models.TextChoices):

        GUEST = "GUEST", "Guest"

        HOST = "HOST", "Host"

    username = None

    email = models.EmailField(
        unique=True
    )

    role = models.CharField(
        max_length=10,
        choices=Role.choices,
        default=Role.GUEST
    )

    objects = UserManager()

    USERNAME_FIELD = "email"

    REQUIRED_FIELDS = []

    def __str__(self):

        return self.email
