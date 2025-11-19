from django import forms
from crypto.models import *


class UserConnexionForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["email","password"]
        labels = {
            "email": "Email",
            "password": "Mot de passe"
        }