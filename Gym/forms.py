from django import forms
from .models import Participant

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Participant
        fields = ['name', 'age', 'email', 'phone', 'category', 'photo']

def clean_age(self):
        age = self.cleaned_data.get("age")
        if age < 18 or age > 60:
            raise forms.ValidationError("Age must be between 18 and 60.")
        return age

