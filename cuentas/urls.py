from django.contrib.auth import views as auth_views
from django.urls import path, reverse_lazy

from . import views
from .forms import OlvideForm

urlpatterns = [
    path('registro/', views.registro, name='registro'),
    path('validar/', views.validar, name='validar'),
    path('ingresar/', views.iniciar_sesion, name='login'),
    path('salir/', views.cerrar_sesion, name='logout'),

    # "Olvidé mi contraseña" con las vistas que trae Django
    path('olvide-contrasena/', auth_views.PasswordResetView.as_view(
        template_name='cuentas/olvide.html',
        form_class=OlvideForm,
        subject_template_name='emails/restablecer_asunto.txt',
        email_template_name='emails/restablecer_contrasena.txt',
        html_email_template_name='emails/restablecer_contrasena.html',
        success_url=reverse_lazy('olvide_enviado'),
    ), name='olvide'),
    path('olvide-contrasena/enviado/', auth_views.PasswordResetDoneView.as_view(
        template_name='cuentas/olvide_enviado.html',
    ), name='olvide_enviado'),
    path('restablecer/<uidb64>/<token>/', views.RestablecerContrasena.as_view(), name='restablecer'),
]
