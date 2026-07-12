from django.contrib import admin
from .models import Company, ContactPerson


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = (
        "company_name",
        "city",
        "phone",
        "email",
        "is_active",
    )

    search_fields = (
        "company_name",
        "nip",
        "city",
    )


@admin.register(ContactPerson)
class ContactPersonAdmin(admin.ModelAdmin):
    list_display = (
        "first_name",
        "last_name",
        "company",
        "phone",
    )

    search_fields = (
        "first_name",
        "last_name",
    )
    