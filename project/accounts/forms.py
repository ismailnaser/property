from typing import Any
from django import forms 
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from . import models
from django.contrib.auth.hashers import make_password

class CustomRegister(forms.ModelForm):

    confirm_password=forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'Confirm Password'}))


    class Meta:
        model=models.CustomUser
        fields=['username','password']
        widgets={
            'username':forms.TextInput(attrs={'placeholder':'Username'}),
            'password':forms.PasswordInput(attrs={'placeholder':'Password'}),
            
        }

    def clean(self):
        cleaned_data=super().clean()
        password=cleaned_data.get('password')
        confirm_password=cleaned_data.get('confirm_password')

        if password and confirm_password and password!=confirm_password:
            self.add_error('confirm_password','the password does not corect')
        return cleaned_data
    
    
class CustomLogin(AuthenticationForm):

    username=forms.CharField(widget=forms.TextInput(attrs={'placeholder':'username'}))

    password=forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'password'}))