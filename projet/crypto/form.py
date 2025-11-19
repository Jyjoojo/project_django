from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from crypto.models import *


class SignUpForm(UserCreationForm):
    email = forms.EmailField(max_length=254, help_text='Requis. Entrez une adresse email valide.', required=True)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["first_name"].widget.attrs.update({
            "class": "form-control",
            "id": "floatingInput",
            })
        self.fields["last_name"].widget.attrs.update({
            "class": "form-control" ,
            "id": "floatingInput",
        })
        self.fields["username"].widget.attrs.update({
            "class": "form-control" ,
            "id": "floatingInput",
        })
        self.fields["email"].widget.attrs.update({
            "class": "form-control" ,
            "id": "floatingInput",
            "placeholder": "name@example.com",
        })
        self.fields["password1"].widget.attrs.update({
            "class": "form-control" ,
            "id": "floatingPassword",
            "placeholder": "name@example.com"
        })
        self.fields["password2"].widget.attrs.update({
            "class": "form-control" ,
            "id": "floatingPassword",
            "placeholder": "name@example.com"
        })

    class Meta:
        model = User
        fields = {'username', 'first_name', 'last_name', 'email', 'password1', 'password2'}
        
        
class CustomUserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'date_joined']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'date_joined': forms.TextInput(attrs={'class': 'form-control', 'readonly': 'readonly'}),
        }
        
class CreatePlateforme(forms.ModelForm):
    class Meta:
        model = Plateforme
        fields = ["nom", "apiKey", "secret", "password"]
        
        
class PlateformeForm(forms.ModelForm):
    class Meta:
        model = Plateforme
        fields = ['nom', 'apiKey', 'secret', 'password']
        widgets = {
            'nom': forms.Select(attrs={
                'class': 'form-select',
                'aria-label': 'Default select example',
                'id': 'inputSelect',
            }),
        }