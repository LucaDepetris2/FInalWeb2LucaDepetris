from django import forms
from django.contrib.auth.forms import PasswordResetForm
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password


class RegistroForm(forms.Form):
    nombre = forms.CharField(label='Nombre y apellido', max_length=150,
                             widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(label='Correo electrónico',
                             widget=forms.EmailInput(attrs={'class': 'form-control'}))
    password1 = forms.CharField(label='Contraseña',
                                widget=forms.PasswordInput(attrs={'class': 'form-control'}),
                                help_text='Mínimo 8 caracteres, que no sea solo numérica ni demasiado común.')
    password2 = forms.CharField(label='Repetir contraseña',
                                widget=forms.PasswordInput(attrs={'class': 'form-control'}))

    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if User.objects.filter(email__iexact=email, is_active=True).exists():
            raise forms.ValidationError('Ya existe una cuenta con este correo electrónico.')
        return email

    def clean(self):
        datos = super().clean()
        password1 = datos.get('password1')
        password2 = datos.get('password2')

        if password1 and password2 and password1 != password2:
            self.add_error('password2', 'Las contraseñas no coinciden.')

        # Validadores de contraseña segura de Django (largo mínimo, comunes, solo números, etc.)
        if password1:
            try:
                validate_password(password1)
            except forms.ValidationError as error:
                self.add_error('password1', error)
        return datos


class ValidarForm(forms.Form):
    email = forms.EmailField(label='Correo electrónico',
                             widget=forms.EmailInput(attrs={'class': 'form-control'}))
    codigo = forms.CharField(label='Código de validación', max_length=6,
                             widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '000000'}))


class LoginForm(forms.Form):
    email = forms.EmailField(label='Correo electrónico',
                             widget=forms.EmailInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label='Contraseña',
                               widget=forms.PasswordInput(attrs={'class': 'form-control'}))


class OlvideForm(PasswordResetForm):
    """Formulario de Django para recuperar la contraseña, con aviso si el correo no está registrado."""

    def clean_email(self):
        email = self.cleaned_data['email']
        if not User.objects.filter(email__iexact=email, is_active=True).exists():
            raise forms.ValidationError('Ese correo no se encuentra registrado.')
        return email
