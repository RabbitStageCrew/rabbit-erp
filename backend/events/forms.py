from django import forms

from .models import Event


class EventForm(forms.ModelForm):

    class Meta:
        model = Event

        fields = [
            "event_number",
            "name",
            "company",
            "contact_person",
            "city",
            "venue",
            "event_date",
            "start_time",
            "end_time",
            "status",
            "transport_provided",
            "accommodation_provided",
            "food_provided",
            "water_provided",
            "client_notes",
        ]

        widgets = {
            "event_number": forms.TextInput(attrs={"class": "form-control"}),
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "company": forms.Select(attrs={"class": "form-select"}),
            "contact_person": forms.Select(attrs={"class": "form-select"}),
            "city": forms.TextInput(attrs={"class": "form-control"}),
            "venue": forms.TextInput(attrs={"class": "form-control"}),
            "event_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control",
                }
            ),
            "start_time": forms.TimeInput(
                attrs={
                    "type": "time",
                    "class": "form-control",
                }
            ),
            "end_time": forms.TimeInput(
                attrs={
                    "type": "time",
                    "class": "form-control",
                }
            ),
            "status": forms.Select(attrs={"class": "form-select"}),
            "client_notes": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                }
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        start = cleaned_data.get("start_time")
        end = cleaned_data.get("end_time")

        if start and end and end <= start:
            raise forms.ValidationError(
                "Godzina zakończenia musi być późniejsza od godziny rozpoczęcia."
            )

        return cleaned_data
    