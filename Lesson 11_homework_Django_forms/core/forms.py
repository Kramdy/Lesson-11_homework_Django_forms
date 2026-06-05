from django import forms

from .models import Film


class FilmForm(forms.ModelForm):
    class Meta:
        model = Film
        fields = ["title", "description", "release_date", "country", "poster"]
        widgets = {
            "title": forms.TextInput(
                attrs={"class": "form-input", "placeholder": "Наприклад, Spirited Away"}
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "form-input form-textarea",
                    "placeholder": "Коротко опишіть сюжет або атмосферу фільму",
                }
            ),
            "release_date": forms.DateInput(
                attrs={"class": "form-input", "type": "date"}
            ),
            "country": forms.TextInput(
                attrs={"class": "form-input", "placeholder": "Японія, США, Франція..."}
            ),
            "poster": forms.ClearableFileInput(
                attrs={"class": "form-input form-file", "accept": "image/*,.svg"}
            ),
        }
