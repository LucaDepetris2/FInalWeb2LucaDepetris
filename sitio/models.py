from django.db import models

# Categorías posibles de una consulta: (valor guardado en la BD, texto que se muestra)
CATEGORIAS = [
    ('comercial', 'Consulta Comercial'),
    ('tecnica', 'Consulta Técnica'),
    ('rrhh', 'Consulta de RRHH'),
    ('general', 'Consulta General'),
]


def clasificar(mensaje):
    """Devuelve la categoría de una consulta según las palabras clave de su mensaje."""
    texto = mensaje.lower()

    if 'precio' in texto or 'costo' in texto or 'tarifa' in texto or 'compra' in texto:
        return 'comercial'
    elif 'soporte' in texto or 'error' in texto or 'problema' in texto or 'ayuda' in texto:
        return 'tecnica'
    elif 'trabajo' in texto or 'cv' in texto or 'empleo' in texto or 'linkedin' in texto:
        return 'rrhh'
    else:
        return 'general'


class Consulta(models.Model):
    nombre = models.CharField('nombre y apellido', max_length=100)
    email = models.EmailField('correo electrónico')
    telefono = models.CharField('teléfono', max_length=20, blank=True)
    mensaje = models.TextField('mensaje')
    categoria = models.CharField('categoría', max_length=20, choices=CATEGORIAS, default='general')
    fecha = models.DateTimeField('fecha', auto_now_add=True)

    class Meta:
        ordering = ['-fecha']  # las más nuevas primero

    def save(self, *args, **kwargs):
        # Cada vez que se guarda (alta o edición) se recalcula la categoría
        self.categoria = clasificar(self.mensaje)
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.nombre} - {self.get_categoria_display()}'
