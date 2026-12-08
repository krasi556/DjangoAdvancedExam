from celery import shared_task
from django.conf import settings
from mailjet_rest import Client

from accounts.models import EmailLog


@shared_task
def send_email(instance_email):
    """

    THIS IS A CELERY TASK FOR THE EMAIL SEND IMPLEMENATION.
    CHECKING IF THE KEYS ARE PROVIDED OTHERWISE  RUNTIME ERROR.
    IF NO EMAIL COMPANY EMAIL IS PROVIDED , RUNTIME ERROR AGAIN.
    BOTH ARE DEPENDANT ON .ENV FOR INFORMATION.
    THEN CREATE THE DATA THAT'S GOING TO BE SEND, USING DICT.
    THE CLIENT USES THE API KEY AND SECRET KEY TO AUTHENTICATE THE HTTP REQUEST  SENT TO MAILJET.
    MAILJET.SEND.CREATE() SENDS  THE REQUEST USING THE DATA AND GETS HTTP RESPONSE BACK FROM MAILJET.
    THEN CHECK FOR ERRORS AND RETURNS THE RESPONSE DATA.

    """
    try:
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
    except Exception as exs:
        EmailLog.objects.create(
            recipient=instance_email,
            sucess=False,
            error_messages=str(exs)[:2000]
        )
        raise
    EmailLog.objects.create(
        recipient=instance_email,
        sucess=True,
    )
    return response_data