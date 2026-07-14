from django import forms

from .models import CrewRequirement


class CrewRequirementForm(forms.ModelForm):

    class Meta:
        model = CrewRequirement

        fields = [
            "role",
            "required_count",
            "hourly_rate",
        ]

        widgets = {
            "role": forms.Select(
                attrs={"class": "form-select"}
            ),
            "required_count": forms.NumberInput(
                attrs={"class": "form-control"}
            ),
            "hourly_rate": forms.NumberInput(
                attrs={"class": "form-control"}
            ),
        }
        