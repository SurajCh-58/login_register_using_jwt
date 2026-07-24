from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField(unique=True)

    # Force email as the unique identifier for authentication
    # alongside username (keeps your serializer working as-is)
    EMAIL_FIELD   = 'email'
    REQUIRED_FIELDS = ['email', 'first_name', 'last_name']  # asked by createsuperuser

    class Meta:
        verbose_name        = 'User'
        verbose_name_plural = 'Users'
        ordering            = ['date_joined']

    def __str__(self):
        return self.username

    # ── Convenience helpers ────────────────────────────────────
    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'.strip() or self.username