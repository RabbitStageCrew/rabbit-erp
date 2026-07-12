from django.db import models
from crm.models import Company, ContactPerson


class Event(models.Model):

    class Status(models.TextChoices):
        NEW = "NEW", "Nowy"
        CONFIRMED = "CONFIRMED", "Potwierdzony"
        IN_PROGRESS = "IN_PROGRESS", "W realizacji"
        COMPLETED = "COMPLETED", "Zakończony"
        CLOSED = "CLOSED", "Rozliczony"

    event_number = models.CharField("Numer eventu", max_length=30, unique=True)
    name = models.CharField("Nazwa wydarzenia", max_length=200)

    company = models.ForeignKey(
        Company,
        on_delete=models.PROTECT,
        related_name="events",
    )

    contact_person = models.ForeignKey(
        ContactPerson,
        on_delete=models.PROTECT,
        related_name="events",
    )

    city = models.CharField("Miasto", max_length=100)
    venue = models.CharField("Obiekt", max_length=200)

    event_date = models.DateField("Data wydarzenia")
    start_time = models.TimeField("Start")
    end_time = models.TimeField("Koniec")

    crew_count = models.PositiveIntegerField(
        "Liczba osób",
        default=0,
    )

    food_provided = models.BooleanField(
        "Zapewnione posiłki",
        default=False,
    )

    water_provided = models.BooleanField(
        "Zapewniona woda",
        default=False,
    )

    transport_provided = models.BooleanField(
        "Zapewniony transport",
        default=False,
    )

    accommodation_provided = models.BooleanField(
        "Zapewniony nocleg",
        default=False,
    )

    client_notes = models.TextField(
        "Uwagi organizacyjne",
        blank=True,
    )

    status = models.CharField(
        "Status",
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-event_date"]
        verbose_name = "Event"
        verbose_name_plural = "Eventy"

    def __str__(self):
        return f"{self.event_number} - {self.name}"


class CrewRequirement(models.Model):

    class Role(models.TextChoices):
        STAGEHAND = "STAGEHAND", "Stagehand"
        CREW_CHIEF = "CREW_CHIEF", "Crew Chief"
        TECHNICIAN = "TECHNICIAN", "Technician"
        RIGGER = "RIGGER", "Rigger"
        DRIVER = "DRIVER", "Driver"

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="requirements",
    )

    role = models.CharField(
        "Rola",
        max_length=30,
        choices=Role.choices,
    )

    required_count = models.PositiveIntegerField(
        "Liczba osób",
        default=1,
    )

    hourly_rate = models.DecimalField(
        "Stawka",
        max_digits=8,
        decimal_places=2,
        default=0,
    )

    class Meta:
        verbose_name = "Zapotrzebowanie"
        verbose_name_plural = "Zapotrzebowanie"

    def __str__(self):
        return f"{self.event} - {self.role} ({self.required_count})"
    