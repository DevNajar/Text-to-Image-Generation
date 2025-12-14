from django import forms
from .models import UserRegistrationModel


class UserRegistrationForm(forms.ModelForm):

    name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your full name'
        }),
        required=True,
        max_length=100
    )

    loginid = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Choose a login ID'
        }),
        required=True,
        max_length=100
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Create a strong password',
            'pattern': '(?=.*\\d)(?=.*[a-z])(?=.*[A-Z]).{8,}',
            'title': 'Must contain at least one number, one uppercase, one lowercase letter, and 8+ characters'
        }),
        required=True,
        max_length=100
    )

    mobile = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter mobile number',
            'pattern': '[6789][0-9]{9}',
            'title': 'Enter a valid 10-digit mobile number'
        }),
        required=True,
        max_length=100
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email address'
        }),
        required=True,
        max_length=100
    )

    class Meta:
        model = UserRegistrationModel
        exclude = ['status']   # IMPORTANT: user cannot set status
