from django.db import models
from events.models import Event
from crew.models import Worker


class Assignment(models.Model):

    class Status(models.TextChoices):
        INVITED = "INVITED", "Zaproszony"
        CONFIRMED = "CONFIRMED", "Potwierdzony"
        DECLINED = "DECLINED", "Odmówił"
        COMPLETED = "COMPLETED", "Zakończony"

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="assignments",
    )

    worker = models.ForeignKey(
        Worker,
        on_delete=models.CASCADE,
        related_name="assignments",
    )

    status = models.CharField(
        "Status",
        max_length=20,
        choices=Status.choices,
        default=Status.INVITED,
    )

    planned_start = models.DateTimeField(
        "Planowany start",
        null=True,
        blank=True,
    )

    planned_end = models.DateTimeField(
        "Planowany koniec",
        null=True,
        blank=True,
    )

    actual_start = models.DateTimeField(
        "Rzeczywisty start",
        null=True,
        blank=True,
    )

    actual_end = models.DateTimeField(
        "Rzeczywisty koniec",
        null=True,
        blank=True,
    )

    notes = models.TextField(
        "Uwagi",
        blank=True,
    )

    class Meta:
        verbose_name = "Przydział"
        verbose_name_plural = "Przydziały"
        unique_together = ("event", "worker")

    def __str__(self):
        return f"{self.worker} → {self.event}"
    