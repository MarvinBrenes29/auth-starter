from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User


class StyledFormMixin:
    """Gives every field the 'form-input' CSS class (defined in input.css)."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-input"


class RegisterForm(StyledFormMixin, UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "email")

    def clean_email(self):
        # Store emails in lowercase and compare ignoring case, so
        # "Ana@mail.com" and "ana@mail.com" count as the same address
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("A user with that email already exists.")
        return email


class LoginForm(StyledFormMixin, AuthenticationForm):
    """Django's login form, only restyled."""