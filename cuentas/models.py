from django.contrib.auth.models import User
from django.db import models


class UsuarioPermitido(models.Model):
    """Correos autorizados a registrarse y usar el Panel de Administración."""
    email = models.EmailField('correo electrónico', unique=True)

    class Meta:
        verbose_name = 'usuario permitido'
        verbose_name_plural = 'usuarios permitidos'

    def __str__(self):
        return self.email


class CodigoValidacion(models.Model):
    """Código de 6 dígitos que se envía por correo para validar una cuenta nueva."""
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    codigo = models.CharField('código', max_length=6)

    def __str__(self):
        return f'{self.usuario.email} - {self.codigo}'
