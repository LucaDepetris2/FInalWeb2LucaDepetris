from datetime import date

from django.contrib import messages
from django.shortcuts import redirect, render

from lumen.correo import enviar_correo

from .forms import ConsultaForm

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


def inicio(request):
    # Las primeras 6 fotos se muestran como destacadas
    contexto = {'destacadas': FOTOS[:6]}
    return render(request, 'sitio/inicio.html', contexto)


def portfolio(request):
    contexto = {'fotos': FOTOS, 'categorias': CATEGORIAS}
    return render(request, 'sitio/portfolio.html', contexto)


def servicios(request):
    servicios = [
        {'titulo': 'Retratos', 'precio_desde': 80000,
         'descripcion': 'Sesiones individuales, familiares o corporativas, en estudio o en exteriores. '
                        'Incluye asesoramiento de vestuario y entrega de 20 fotografías editadas en alta resolución.'},
        {'titulo': 'Eventos', 'precio_desde': 250000,
         'descripcion': 'Cobertura de casamientos, cumpleaños y eventos empresariales. '
                        'Registro documental y natural de cada momento, con galería online privada para compartir.'},
        {'titulo': 'Moda', 'precio_desde': 180000,
         'descripcion': 'Producciones editoriales, lookbooks y campañas para marcas y diseñadores. '
                        'Trabajo en equipo con estilistas y maquilladores para lograr una estética cuidada.'},
        {'titulo': 'Productos', 'precio_desde': 120000,
         'descripcion': 'Fotografía de producto para tiendas online, catálogos y redes sociales. '
                        'Fondos neutros o ambientados según la identidad de cada marca.'},
    ]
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
