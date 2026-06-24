from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class OzbekchaRegisterForm(UserCreationForm):
    username = forms.CharField(
        label="Foydalanuvchi nomi",
        help_text="Majburiy. Kamida 4 ta belgi. Harflar va raqamlar.",
        error_messages={
            'duplicate_username': "Bunday foydalanuvchi nomi allaqachon mavjud."
        }
    )