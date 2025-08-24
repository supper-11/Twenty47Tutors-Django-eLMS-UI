
from django.core.mail import send_mail as dj_send_mail
from django.conf import settings
def send_email(subject: str, body: str, to: list[str]):
    if not to: return
    dj_send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, to, fail_silently=True)
