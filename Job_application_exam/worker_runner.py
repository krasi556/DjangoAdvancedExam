import logging
from celery.contrib.testing.worker import setup_app_for_worker
from celery.worker import WorkController
from Job_application_exam.celery import app

logger = logging.getLogger(__name__)


def start_worker_in_thread():
    try:
        setup_app_for_worker(
            app,
            loglevel='INFO',
            logfile=None,
        )
        def on_worker_ready(consumer):
            logger.info('Celery worker started. Listening to queue: emails')

        worker = WorkController(
            app=app,
            queues=['emails'],
            pool='solo',
            concurrency=1,
            loglevel='INFO',
            without_gossip=True,
            without_mingle=True,
            without_heartbeat=True,
            ready_callback=on_worker_ready,
        )
        logger.info('Starting Celery worker...')
        worker.start()
    except Exception:
        logger.exception('Celery worker failed to start.')
        raise
