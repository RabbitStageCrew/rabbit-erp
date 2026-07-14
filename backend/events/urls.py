from django.urls import path

from .views import (
    event_list,
    event_create,
    event_detail,
    event_update,
    requirement_create,
)

urlpatterns = [
    path("", event_list, name="event_list"),
    path("new/", event_create, name="event_create"),
    path("<int:pk>/", event_detail, name="event_detail"),
    path("<int:pk>/edit/", event_update, name="event_update"),
    path(
        "<int:pk>/requirements/new/",
        requirement_create,
        name="requirement_create",
    ),
]
