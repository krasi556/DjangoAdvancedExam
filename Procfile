web: gunicorn Job_application_exam.wsgi:application --workers 1

worker: celery -A Job_application_exam worker --loglevel=INFO --queues=emails --pool=solo --concurrency=1
