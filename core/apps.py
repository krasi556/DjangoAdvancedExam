from django.apps import AppConfig
import os
class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'
    def ready(self):
        if not os.environ.get('IS_WEB_PROCESS'):
            return
        import threading
        from Job_application_exam.worker_runner import start_worker_in_thread

        threading.Thread(
            target=start_worker_in_thread,
            daemon=True,
        ).start()

