from django import forms
from .models import Game

class GameForm(forms.ModelForm):
    release_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={"type": "date"})
    )

    class Meta:
        model = Game
        exclude = ["player"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Enter game title..."}),
            "screenshot_url": forms.URLInput(attrs={"placeholder": "Enter screenshot URL..."}),
        }


class DeleteGameForm(forms.ModelForm):
    class Meta:
        model = Game
        fields = ['title', 'level', 'screenshot_url']
        widgets = {
            'title': forms.TextInput(attrs={'readonly': 'readonly'}),
            'level': forms.NumberInput(attrs={'readonly': 'readonly'}),
            'screenshot_url': forms.URLInput(attrs={'readonly': 'readonly'}),
        }