from datetime import date, datetime, timedelta

import requests

from django.contrib import messages
from django.shortcuts import redirect, render
from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny

from lumen.correo import enviar_correo

from .forms import ConsultaForm
from .models import Consulta, Servicio
from .serializers import ConsultaSerializer

# Fotografías del portfolio: archivo (dentro de static), título y categoría
FOTOS = [
    {'archivo': 'sitio/img/retrato-1.jpg', 'titulo': 'Mirada', 'categoria': 'retratos'},
    {'archivo': 'sitio/img/eventos-1.jpg', 'titulo': 'En vivo', 'categoria': 'eventos'},
    {'archivo': 'sitio/img/moda-1.jpg', 'titulo': 'Estilo urbano', 'categoria': 'moda'},
    {'archivo': 'sitio/img/productos-1.jpg', 'titulo': 'Vintage', 'categoria': 'productos'},
    {'archivo': 'sitio/img/retrato-2.jpg', 'titulo': 'Primavera', 'categoria': 'retratos'},
    {'archivo': 'sitio/img/eventos-2.jpg', 'titulo': 'Celebración', 'categoria': 'eventos'},
    {'archivo': 'sitio/img/moda-2.jpg', 'titulo': 'Elegancia', 'categoria': 'moda'},
    {'archivo': 'sitio/img/productos-2.jpg', 'titulo': 'Té de la tarde', 'categoria': 'productos'},
    {'archivo': 'sitio/img/retrato-3.jpg', 'titulo': 'Luz natural', 'categoria': 'retratos'},
    {'archivo': 'sitio/img/eventos-3.jpg', 'titulo': 'Juntos', 'categoria': 'eventos'},
    {'archivo': 'sitio/img/moda-3.jpg', 'titulo': 'Atardecer', 'categoria': 'moda'},
    {'archivo': 'sitio/img/productos-3.jpg', 'titulo': 'Palabras', 'categoria': 'productos'},
    {'archivo': 'sitio/img/retrato-4.jpg', 'titulo': 'Detrás de cámara', 'categoria': 'retratos'},
    {'archivo': 'sitio/img/eventos-4.jpg', 'titulo': 'Encuentro', 'categoria': 'eventos'},
    {'archivo': 'sitio/img/moda-4.jpg', 'titulo': 'Caminata', 'categoria': 'moda'},
    {'archivo': 'sitio/img/productos-4.jpg', 'titulo': 'Café de autor', 'categoria': 'productos'},
]

CATEGORIAS = ['retratos', 'eventos', 'moda', 'productos']


def obtener_hora_dorada():
    """
    Consume la API externa Sunrise-Sunset (https://api.sunrise-sunset.org) para obtener
    el amanecer y el atardecer de hoy en Buenos Aires y calcular la hora dorada.
    Devuelve None si la API no responde.
    """
    url = 'https://api.sunrise-sunset.org/json'
    parametros = {
        'lat': -34.6037,
        'lng': -58.3816,
        'formatted': 0,  # horarios en formato ISO
        'tzid': 'America/Argentina/Buenos_Aires',
    }
    try:
        respuesta = requests.get(url, params=parametros, timeout=5)
        datos = respuesta.json()['results']
    except Exception:
        return None

    amanecer = datetime.fromisoformat(datos['sunrise'])
    atardecer = datetime.fromisoformat(datos['sunset'])
    return {
        'amanecer': amanecer,
        'atardecer': atardecer,
        # La hora dorada es aproximadamente la primera hora después del amanecer y la última antes del atardecer
        'dorada_manana_fin': amanecer + timedelta(hours=1),
        'dorada_tarde_inicio': atardecer - timedelta(hours=1),
    }


def inicio(request):
    contexto = {
        'destacadas': FOTOS[:6],  # las primeras 6 fotos se muestran como destacadas
        'luz': obtener_hora_dorada(),
    }
    return render(request, 'sitio/inicio.html', contexto)


def portfolio(request):
    contexto = {'fotos': FOTOS, 'categorias': CATEGORIAS}
    return render(request, 'sitio/portfolio.html', contexto)


def servicios(request):
    # El contenido sale de la base de datos: se administra desde el CMS del panel
    servicios = Servicio.objects.all()
    return render(request, 'sitio/servicios.html', {'servicios': servicios})


def sobre_mi(request):
    anio_inicio = 2012
    contexto = {
        'anios_experiencia': date.today().year - anio_inicio,
        'trayectoria': [
            {'anio': 2012, 'texto': 'Primeros trabajos como asistente de fotografía de moda.'},
            {'anio': 2015, 'texto': 'Fundación de Lumen Photography en Buenos Aires.'},
            {'anio': 2019, 'texto': 'Primera exposición individual: "Luz y silencio".'},
            {'anio': 2023, 'texto': 'Más de 300 eventos cubiertos y campañas para marcas locales.'},
        ],
    }
    return render(request, 'sitio/sobre_mi.html', contexto)


def contacto(request):
    if request.method == 'POST':
        form = ConsultaForm(request.POST)
        if form.is_valid():
            consulta = form.save()  # al guardar se clasifica automáticamente

            enviado = enviar_correo(
                'Recibimos tu consulta - Lumen Photography',
                'emails/confirmacion_consulta.html',
                {'consulta': consulta},
                consulta.email,
            )
            if enviado:
                messages.success(request, 'Tu consulta fue enviada correctamente. Te enviamos un correo de confirmación.')
            else:
                messages.warning(request, 'Tu consulta fue recibida, pero no pudimos enviarte el correo de confirmación.')
            return redirect('contacto')
    else:
        form = ConsultaForm()

    return render(request, 'sitio/contacto.html', {'form': form})


class ConsultasAPI(ListAPIView):
    """API propia (Django REST Framework): lista en JSON las consultas guardadas en PostgreSQL."""
    queryset = Consulta.objects.all()
    serializer_class = ConsultaSerializer
    authentication_classes = []        # sin autenticación, como pide la consigna
    permission_classes = [AllowAny]    # cualquiera puede consultarla
