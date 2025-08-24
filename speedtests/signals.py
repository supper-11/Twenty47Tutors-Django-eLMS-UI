
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from .models import SpeedTestResult

@receiver(post_save, sender=SpeedTestResult)
def notify_speedtest(sender, instance, created, **kwargs):
    if not created: return
    subject = f"Speed Test Result: {instance.test_name}"
    text = f"{instance.student.user.username} scored {instance.score} on {instance.test_name}."
    if instance.student.user.email:
        send_mail(subject, text, settings.DEFAULT_FROM_EMAIL, [instance.student.user.email], fail_silently=True)
    for parent in instance.student.parents.all():
        if parent.user.email:
            send_mail(subject, text, settings.DEFAULT_FROM_EMAIL, [parent.user.email], fail_silently=True)
