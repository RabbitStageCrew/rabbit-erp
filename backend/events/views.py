from django.shortcuts import get_object_or_404, redirect, render

from .crew_forms import CrewRequirementForm
from .forms import EventForm
from .models import Event


def event_list(request):
    events = Event.objects.select_related("company").order_by("event_date")

    return render(
        request,
        "events/list.html",
        {
            "events": events,
        },
    )


def event_create(request):

    if request.method == "POST":
        form = EventForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("event_list")

    else:
        form = EventForm()

    return render(
        request,
        "events/create.html",
        {
            "form": form,
        },
    )


def event_detail(request, pk):
    event = get_object_or_404(
        Event.objects.select_related(
            "company",
            "contact_person",
        ).prefetch_related(
            "requirements",
            "assignments__worker",
        ),
        pk=pk,
    )

    return render(
        request,
        "events/detail.html",
        {
            "event": event,
        },
    )


def event_update(request, pk):
    event = get_object_or_404(Event, pk=pk)

    if request.method == "POST":
        form = EventForm(request.POST, instance=event)

        if form.is_valid():
            form.save()
            return redirect("event_detail", pk=event.pk)

    else:
        form = EventForm(instance=event)

    return render(
        request,
        "events/create.html",
        {
            "form": form,
        },
    )


def requirement_create(request, pk):
    event = get_object_or_404(Event, pk=pk)

    if request.method == "POST":
        form = CrewRequirementForm(request.POST)

        if form.is_valid():
            requirement = form.save(commit=False)
            requirement.event = event
            requirement.save()

            return redirect("event_detail", pk=event.pk)

    else:
        form = CrewRequirementForm()

    return render(
        request,
        "events/requirement_form.html",
        {
            "event": event,
            "form": form,
        },
    )
