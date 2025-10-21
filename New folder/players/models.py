from django.core.exceptions import ValidationError
from django.db import models
import re

class Player(models.Model):
    nickname = models.CharField(
        max_length=60,
        unique=True,
        help_text="*Allowed nicknames contain letters and digits."
    )
    email = models.CharField(
        max_length=60,
        unique=True,
    )
    achievements = models.TextField(
        blank=True,
        null=True,
        help_text="*Share your achievements."
    )
    is_pro = models.BooleanField(default=False)

    def clean(self):
        if not re.match(r'^[a-zA-Z0-9]+$', self.nickname):
            raise ValidationError("Nickname must contain only letters and digits!")