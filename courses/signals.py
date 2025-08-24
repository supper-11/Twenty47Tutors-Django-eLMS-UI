
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from django.core.mail import send_mail
from .models import CourseContent
from notifications.utils.sms import send_sms

@receiver(post_save, sender=CourseContent)
def notify_new_content(sender, instance, created, **kwargs):
    if not created: return
    course = instance.course
    subject = f"New content posted: {instance.title}"
    text = f'New content "{instance.title}" has been posted for {course}.'
    for student in course.students.all():
        if student.user.email:
            send_mail(subject, text, settings.DEFAULT_FROM_EMAIL, [student.user.email], fail_silently=True)
        for parent in student.parents.all():
            if parent.user.email:
                send_mail("Your child has new content", f'{student.user.username} has new content "{instance.title}".', settings.DEFAULT_FROM_EMAIL, [parent.user.email], fail_silently=True)
        if student.phone_number:
            try: send_sms(student.phone_number, text)
            except Exception: pass
        for parent in student.parents.all():
            if parent.phone_number:
                try: send_sms(parent.phone_number, text)
                except Exception: pass
