import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Job_application_exam.settings')
app = Celery('DjangoAdvanced')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
