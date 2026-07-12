from django.db import models


class Company(models.Model):
    company_name = models.CharField("Nazwa firmy", max_length=200)
    nip = models.CharField("NIP", max_length=20, blank=True)
    email = models.EmailField("E-mail", blank=True)
    phone = models.CharField("Telefon", max_length=30, blank=True)

    street = models.CharField("Ulica", max_length=150, blank=True)
    city = models.CharField("Miasto", max_length=100, blank=True)
    postal_code = models.CharField("Kod pocztowy", max_length=10, blank=True)

    website = models.URLField("WWW", blank=True)

    notes = models.TextField("Uwagi", blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Firma"
        verbose_name_plural = "Firmy"

    def __str__(self):
        return self.company_name


class ContactPerson(models.Model):
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="contacts"
    )

    first_name = models.CharField("Imię", max_length=100)
    last_name = models.CharField("Nazwisko", max_length=100)

    position = models.CharField("Stanowisko", max_length=150, blank=True)

    phone = models.CharField("Telefon", max_length=30, blank=True)
    email = models.EmailField("E-mail", blank=True)

    notes = models.TextField(blank=True)

    class Meta:
        verbose_name = "Osoba kontaktowa"
        verbose_name_plural = "Osoby kontaktowe"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    