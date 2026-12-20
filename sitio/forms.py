from django import forms

from .models import Consulta


class ConsultaForm(forms.ModelForm):
    class Meta:
        model = Consulta
        fields = ['nombre', 'email', 'telefono', 'mensaje']  # la categoría se calcula sola
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tu nombre y apellido'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'tu@correo.com'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Opcional'}),
            'mensaje': forms.Textarea(attrs={'class': 'form-control', 'rows': 5,
                                             'placeholder': 'Contame qué necesitás: tipo de sesión, fecha, lugar...'}),
        }

    def clean_mensaje(self):
        mensaje = self.cleaned_data['mensaje']
        if len(mensaje.strip()) < 10:
            raise forms.ValidationError('El mensaje debe tener al menos 10 caracteres.')
        return mensaje

    def clean_telefono(self):
        telefono = self.cleaned_data['telefono']
        if telefono and not telefono.replace(' ', '').replace('-', '').replace('+', '').isdigit():
            raise forms.ValidationError('El teléfono solo puede contener números, espacios, guiones y +.')
        return telefono
