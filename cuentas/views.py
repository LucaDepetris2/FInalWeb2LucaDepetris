import random
from urllib.parse import urlencode

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.views import PasswordResetConfirmView
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect, render
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_POST

from lumen.correo import enviar_correo

from .forms import LoginForm, RegistroForm, ValidarForm
from .models import CodigoValidacion, UsuarioPermitido


def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']

            # 1) Solo pueden registrarse los correos de la tabla de usuarios permitidos
            if not UsuarioPermitido.objects.filter(email__iexact=email).exists():
                messages.error(request, 'Acceso restringido. No está autorizado a utilizar este sistema.')
                return render(request, 'cuentas/registro.html', {'form': form})

            # 2) Si ya se había registrado sin validar, se descarta ese registro anterior
            User.objects.filter(email__iexact=email, is_active=False).delete()

            # 3) Se crea el usuario inactivo hasta que valide su cuenta
            usuario = User.objects.create_user(
                username=email,
                email=email,
                password=form.cleaned_data['password1'],
                first_name=form.cleaned_data['nombre'],
                is_active=False,
            )

            # 4) Se genera el código y se envía por correo junto al enlace de validación
            codigo = str(random.randint(100000, 999999))
            CodigoValidacion.objects.create(usuario=usuario, codigo=codigo)
            enlace = request.build_absolute_uri(reverse('validar') + '?' + urlencode({'email': email}))
            enviar_correo(
                'Validá tu cuenta - Lumen Photography',
                'emails/validacion_cuenta.html',
                {'usuario': usuario, 'codigo': codigo, 'enlace': enlace},
                email,
            )

            messages.success(request, 'Le llegará un correo para validar su cuenta.')
            return redirect('validar')
    else:
        form = RegistroForm()

    return render(request, 'cuentas/registro.html', {'form': form})


def validar(request):
    if request.method == 'POST':
        form = ValidarForm(request.POST)
        if form.is_valid():
            registro = CodigoValidacion.objects.filter(
                usuario__email__iexact=form.cleaned_data['email'],
                codigo=form.cleaned_data['codigo'],
            ).first()

            if registro:
                usuario = registro.usuario
                usuario.is_active = True  # se habilita el acceso
                usuario.save()
                registro.delete()
                messages.success(request, 'Su cuenta fue validada. Ya puede iniciar sesión.')
                return redirect('login')

            messages.error(request, 'El código ingresado no es correcto.')
    else:
        # El enlace del correo trae el email en la URL para precargarlo
        form = ValidarForm(initial={'email': request.GET.get('email', '')})

    return render(request, 'cuentas/validar.html', {'form': form})


def iniciar_sesion(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            usuario = authenticate(request, email=email, password=form.cleaned_data['password'])

            if usuario:
                login(request, usuario)
                messages.success(request, f'Bienvenido/a, {usuario.first_name}.')
                return redirect('dashboard')

            if User.objects.filter(email__iexact=email, is_active=False).exists():
                messages.error(request, 'Su cuenta todavía no fue validada. Revise su correo electrónico.')
            else:
                messages.error(request, 'Correo electrónico o contraseña incorrectos.')
    else:
        form = LoginForm()

    return render(request, 'cuentas/login.html', {'form': form})


@require_POST
def cerrar_sesion(request):
    logout(request)
    messages.success(request, 'Cerró sesión correctamente.')
    return redirect('inicio')


class RestablecerContrasena(SuccessMessageMixin, PasswordResetConfirmView):
    """Vista de Django para elegir la nueva contraseña; al terminar redirige al inicio de sesión."""
    template_name = 'cuentas/restablecer.html'
    success_url = reverse_lazy('login')
    success_message = 'Su contraseña fue restablecida. Ya puede iniciar sesión.'
