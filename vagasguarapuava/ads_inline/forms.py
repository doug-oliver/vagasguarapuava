# vagasguarapuava/ads_inline/forms.py
from django import forms

from .models import InlineAd


class InlineAdForm(forms.ModelForm):
    class Meta:
        model = InlineAd
        fields = [
            "title",
            "image_desktop",
            "image_mobile",
            "url",
            "target",
            "start_date",
            "end_date",
            "is_active",
        ]
        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}),
            "end_date": forms.DateInput(attrs={"type": "date"}),
        }
