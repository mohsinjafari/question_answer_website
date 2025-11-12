from django.contrib.auth import get_user_model
from django import forms
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', "password1", "password2"]


class ProfileForm(forms.Form):
    username = forms.CharField(max_length=200)
    first_name = forms.CharField(max_length=200, required=False)
    last_name = forms.CharField(max_length=200, required=False)

    bio = forms.CharField(widget=forms.Textarea(),required=False)
    location = forms.CharField(max_length=200, required=False)