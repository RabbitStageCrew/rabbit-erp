from django.contrib import admin
from .models import Event, CrewRequirement
from operations.models import Assignment


class CrewRequirementInline(admin.TabularInline):
    model = CrewRequirement
    extra = 1


class AssignmentInline(admin.TabularInline):
    model = Assignment
    extra = 1


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "event_number",
        "name",
        "company",
        "event_date",
        "status",
    )

    list_filter = (
        "status",
        "event_date",
    )

    search_fields = (
        "event_number",
        "name",
        "company__company_name",
    )

    inlines = (
        CrewRequirementInline,
        AssignmentInline,
    )
    fieldsets = (
    (
        "Podstawowe informacje",
        {
            "fields": (
                "event_number",
                "name",
                "company",
                "contact_person",
                "status",
            )
        },
    ),
    (
        "Lokalizacja",
        {
            "fields": (
                "city",
                "venue",
                "event_date",
                "start_time",
                "end_time",
            )
        },
    ),
    (
        "Organizacja",
        {
            "fields": (
                "crew_count",
                "food_provided",
                "water_provided",
                "transport_provided",
                "accommodation_provided",
                "client_notes",
            )
        },
    ),
)