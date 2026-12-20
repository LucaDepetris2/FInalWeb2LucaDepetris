from django.db import migrations

# Servicios con los que arranca la página (después se editan desde el CMS)
SERVICIOS = [
    {'orden': 1, 'titulo': 'Retratos', 'precio_desde': 80000,
     'descripcion': 'Sesiones individuales, familiares o corporativas, en estudio o en exteriores. '
                    'Incluye asesoramiento de vestuario y entrega de 20 fotografías editadas en alta resolución.'},
    {'orden': 2, 'titulo': 'Eventos', 'precio_desde': 250000,
     'descripcion': 'Cobertura de casamientos, cumpleaños y eventos empresariales. '
                    'Registro documental y natural de cada momento, con galería online privada para compartir.'},
    {'orden': 3, 'titulo': 'Moda', 'precio_desde': 180000,
     'descripcion': 'Producciones editoriales, lookbooks y campañas para marcas y diseñadores. '
                    'Trabajo en equipo con estilistas y maquilladores para lograr una estética cuidada.'},
    {'orden': 4, 'titulo': 'Productos', 'precio_desde': 120000,
     'descripcion': 'Fotografía de producto para tiendas online, catálogos y redes sociales. '
                    'Fondos neutros o ambientados según la identidad de cada marca.'},
]


def cargar_servicios(apps, schema_editor):
    Servicio = apps.get_model('sitio', 'Servicio')
    for datos in SERVICIOS:
        Servicio.objects.create(**datos)


def borrar_servicios(apps, schema_editor):
    Servicio = apps.get_model('sitio', 'Servicio')
    Servicio.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('sitio', '0002_servicio'),
    ]

    operations = [
        migrations.RunPython(cargar_servicios, borrar_servicios),
    ]
