from django import forms
from app1.models import hod_model,faculty_model
class hod_form(forms.ModelForm):
    class Meta:
        model=hod_model
        fields="__all__"

class faculty_form(forms.ModelForm):
    class Meta:
        model=faculty_model
        fields="__all__"