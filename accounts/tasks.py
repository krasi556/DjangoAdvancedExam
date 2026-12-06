from celery import shared_task
from django.conf import settings
from mailjet_rest import Client

@shared_task
def send_email(instance_email):
    if not settings.MAILJET_API_KEY or not settings.MAILJET_SECRET_KEY:
        raise RuntimeError('Mailjet API credentials are missing.')
    if not settings.COMPANY_EMAIL:
        raise RuntimeError('COMPANY_EMAIL is not configured.')
    data = {
        'Messages': [
            {
                'From': {
                    'Email': settings.COMPANY_EMAIL,
                },
                'To': [
                    {
                        'Email': instance_email,
                    }
                ],
                'Subject': 'Account created',
                'TextPart': 'acc was created',
            }
        ]
    }
    with Client(
        auth=(settings.MAILJET_API_KEY, settings.MAILJET_SECRET_KEY),
        version='v3.1',
        timeout=30,
    ) as mailjet:
        response = mailjet.send.create(data=data)
    response_data = response.json()
    if response.status_code != 200:
        raise RuntimeError(
            f'Mailjet API error ({response.status_code}): {response_data}'
        )
    messages = response_data.get('Messages', [])
    if not messages or messages[0].get('Status') != 'success':
        raise RuntimeError(
            f'Mailjet did not accept the message: {response_data}'
        )

    return response_data
@shared_task
def celery_health_check():
    return 'Celery worker processed the task successfully.'
