from django import forms

class UserPreferenceForm(forms.Form):
    skills = forms.CharField(max_length=200, required=False)
    location = forms.CharField(max_length=100, required=False)