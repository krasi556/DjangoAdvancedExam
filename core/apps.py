import os
import threading
from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    _worker_thread_started = False

    def ready(self):
        if os.environ.get('IS_WEB_PROCESS') != '1':
            return
        if self._worker_thread_started:
            return

        from Job_application_exam.worker_runner import start_worker_in_thread

        worker_thread = threading.Thread(
            target=start_worker_in_thread,
            name='celery-worker',
            daemon=True,
        )
        worker_thread.start()
        self._worker_thread_started = True