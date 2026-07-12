from django.db import models


class Worker(models.Model):

    class Role(models.TextChoices):
        STAGEHAND = "STAGEHAND", "Stagehand"
        CREW_CHIEF = "CREW_CHIEF", "Crew Chief"
        TECHNICIAN = "TECHNICIAN", "Technician"
        RIGGER = "RIGGER", "Rigger"
        DRIVER = "DRIVER", "Driver"

    first_name = models.CharField("Imię", max_length=100)
    last_name = models.CharField("Nazwisko", max_length=100)

    phone = models.CharField("Telefon", max_length=30)
    email = models.EmailField("E-mail", blank=True)

    city = models.CharField("Miasto", max_length=100, blank=True)

    role = models.CharField(
        "Rola",
        max_length=30,
        choices=Role.choices,
        default=Role.STAGEHAND,
    )

    hourly_rate = models.DecimalField(
        "Stawka godzinowa",
        max_digits=8,
        decimal_places=2,
        default=0,
    )

    active = models.BooleanField("Aktywny", default=True)

    class Meta:
        verbose_name = "Pracownik"
        verbose_name_plural = "Pracownicy"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    