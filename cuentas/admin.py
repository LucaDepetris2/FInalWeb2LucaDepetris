from django.contrib import admin

from .models import CodigoValidacion, UsuarioPermitido

admin.site.register(UsuarioPermitido)
admin.site.register(CodigoValidacion)
