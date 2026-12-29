import re

from django import forms
from django.utils import timezone

from .content import ASK_GUEST_PHONE
from .models import Enquiry


class EnquiryForm(forms.ModelForm):
    # Hidden from people; automated spam tends to fill it in.
    website = forms.CharField(required=False, widget=forms.TextInput(
        attrs={"tabindex": "-1", "autocomplete": "off"}))

    class Meta:
        model = Enquiry
        fields = ["name", "phone", "check_in", "check_out", "adults", "children", "infants"]
        widgets = {
            "name": forms.TextInput(attrs={"autocomplete": "name"}),
            "phone": forms.TextInput(attrs={"type": "tel", "autocomplete": "tel"}),
            "check_in": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
            "check_out": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        today = timezone.localdate().isoformat()
        for name in ("check_in", "check_out"):
            self.fields[name].widget.attrs["min"] = today
        for name, least in (("adults", 1), ("children", 0), ("infants", 0)):
            self.fields[name].widget.attrs.update({"min": least, "max": 50, "inputmode": "numeric"})
        if ASK_GUEST_PHONE:
            self.fields["phone"].required = True
        else:
            del self.fields["phone"]

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not re.fullmatch(r"\+?[\d\s()-]+", phone) or not 8 <= len(re.sub(r"\D", "", phone)) <= 15:
            raise forms.ValidationError("Enter a phone number with 8 to 15 digits.")
        return phone

    def clean_check_in(self):
        day = self.cleaned_data["check_in"]
        if day < timezone.localdate():
            raise forms.ValidationError("Choose today or a later date.")
        return day

    def _count(self, name, least):
        number = self.cleaned_data[name]
        if not least <= number <= 50:
            raise forms.ValidationError(f"Enter a number from {least} to 50.")
        return number

    def clean_adults(self):
        return self._count("adults", 1)

    def clean_children(self):
        return self._count("children", 0)

    def clean_infants(self):
        return self._count("infants", 0)

    def clean(self):
        data = super().clean()
        if data.get("check_in") and data.get("check_out") and data["check_out"] <= data["check_in"]:
            self.add_error("check_out", "Choose a date after check-in.")
        return data
