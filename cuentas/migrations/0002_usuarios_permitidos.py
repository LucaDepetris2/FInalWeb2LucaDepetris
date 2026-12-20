from django.db import migrations

# Correos autorizados a registrarse (se cargan automáticamente al hacer migrate, local y en Render)
CORREOS = ['annavillegas@live.com.ar', 'lucadepetris2@gmail.com']


def cargar_permitidos(apps, schema_editor):
    UsuarioPermitido = apps.get_model('cuentas', 'UsuarioPermitido')
    for email in CORREOS:
        UsuarioPermitido.objects.get_or_create(email=email)


def borrar_permitidos(apps, schema_editor):
    UsuarioPermitido = apps.get_model('cuentas', 'UsuarioPermitido')
    UsuarioPermitido.objects.filter(email__in=CORREOS).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('cuentas', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(cargar_permitidos, borrar_permitidos),
    ]
