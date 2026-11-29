from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail


@shared_task(queue='emails')
def send_email(instance_email):
    send_mail(
        subject='Account created',
        message='acc was created',
        from_email=settings.COMPANY_EMAIL,
        recipient_list=[instance_email]
    )
