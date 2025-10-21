from django import forms
from .models import Player

class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ['nickname', 'email', 'achievements', 'is_pro']
        help_texts = {
            'nickname': '*Allowed nicknames contain letters and digits.',
            'achievements': '*Share your achievements.',
        }
        error_messages = {
            'nickname': {
                'unique': "That nickname is already in use!",
                'min_length': "Ensure nickname has at least 3 characters.",
            },
            'email': {
                'unique': "That email is already registered!",
            }
        }

    def clean_nickname(self):
        nickname = self.cleaned_data['nickname']
        if len(nickname) < 3:
            raise forms.ValidationError("Ensure nickname has at least 3 characters.")
        if not nickname.isalnum():
            raise forms.ValidationError("Nickname must contain only letters and digits!")
        return nickname


class PlayerEditForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ['nickname', 'achievements', 'is_pro']
        help_texts = {
            'nickname': '*Allowed nicknames contain letters and digits.',
            'achievements': '*Share your achievements.',
        }
        error_messages = {
            'nickname': {
                'unique': "That nickname is already in use!",
                'min_length': "Ensure nickname has at least 3 characters.",
            }
        }

    def clean_nickname(self):
        nickname = self.cleaned_data['nickname']
        if len(nickname) < 3:
            raise forms.ValidationError("Ensure nickname has at least 3 characters.")
        if not nickname.isalnum():
            raise forms.ValidationError("Nickname must contain only letters and digits!")
        return nickname