from django.contrib.auth.backends import ModelBackend
from django.contrib.auth.models import User


class EmailBackend(ModelBackend):
    """Permite iniciar sesión con correo electrónico y contraseña (en lugar de nombre de usuario)."""

    def authenticate(self, request, email=None, password=None, **kwargs):
        usuario = User.objects.filter(email__iexact=email).first()

        # Solo se autentica si existe, la contraseña es correcta y la cuenta está activa (validada)
        if usuario and usuario.check_password(password) and self.user_can_authenticate(usuario):
            return usuario
        return None
