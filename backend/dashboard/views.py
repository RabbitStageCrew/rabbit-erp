from django.shortcuts import render

from crm.models import Company
from crew.models import Worker
from events.models import Event


def dashboard(request):
    context = {
        "companies_count": Company.objects.count(),
        "workers_count": Worker.objects.count(),
        "events_count": Event.objects.count(),
        "latest_events": Event.objects.order_by("event_date")[:5],
    }

    return render(
        request,
        "dashboard/index.html",
        context,
    )