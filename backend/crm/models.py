from django.db import models


class Client(models.Model):
    company_name = models.CharField("Nazwa firmy", max_length=200)
    contact_person = models.CharField("Osoba kontaktowa", max_length=150)
    phone = models.CharField("Telefon", max_length=30)
    email = models.EmailField("E-mail", blank=True)
    city = models.CharField("Miasto", max_length=100, blank=True)
    notes = models.TextField("Uwagi", blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Klient"
        verbose_name_plural = "Klienci"

    def __str__(self):
        return self.company_name
    