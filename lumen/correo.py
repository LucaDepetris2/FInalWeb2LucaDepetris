from django.conf import settings
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags


def enviar_correo(asunto, template, contexto, destinatario):
    """
    Envía un correo HTML usando un template de la carpeta templates/emails.
    Devuelve True si se envió y False si hubo un error (por ejemplo en Render, que bloquea SMTP).
    """
    html = render_to_string(template, contexto)
    try:
        send_mail(
            subject=asunto,
            message=strip_tags(html),  # versión en texto plano
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[destinatario],
            html_message=html,
        )
        return True
    except Exception as error:
        print('Error al enviar el correo:', error)
        return False
