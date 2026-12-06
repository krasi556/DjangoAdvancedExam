from celery.worker import WorkController
from Job_application_exam.celery import app
def start_worker_in_thread():
    worker = WorkController(
        app=app,
        queues=['emails'],
        pool='solo',
        concurrency=1,
        loglevel='info',
        without_gossip=True,
        without_mingle=True,
        without_heartbeat=True,
    )
    worker.start()
