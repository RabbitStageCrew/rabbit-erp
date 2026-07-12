from django.contrib import admin
from .models import Assignment


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = (
        "event",
        "worker",
        "status",
    )

    list_filter = (
        "status",
    )

    search_fields = (
        "worker__first_name",
        "worker__last_name",
        "event__event_number",
    )
    