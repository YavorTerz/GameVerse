from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator

class Game(models.Model):
    PC = "PC Games"
    CONSOLE = "Console Games"
    OTHER = "Other Games"

    PLATFORM_CHOICES = [
        (PC, "PC Games"),
        (CONSOLE, "Console Games"),
        (OTHER, "Other Games"),
    ]

    title = models.CharField(max_length=130, validators=[MinLengthValidator(3)])
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES, default=OTHER)
    release_date = models.DateField()
    level = models.SmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)], default=1)
    screenshot_url = models.URLField(blank=True, null=True)
    player = models.ForeignKey("players.Player", on_delete=models.CASCADE, editable=False)

    def __str__(self):
        return self.title