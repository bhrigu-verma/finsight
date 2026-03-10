"""
FinSight India — Celery application and task configuration.

Celery workers handle:
- Periodic data collection (NSE, BSE, news, FII/DII)
- Sentiment analysis pipeline
- Report generation (async)
- Red flag scanning
- Portfolio alerts
"""

from celery import Celery
from celery.schedules import crontab

from app.config import settings

celery_app = Celery(
    "finsight",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Kolkata",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=300,  # 5 min hard limit
    task_soft_time_limit=240,  # 4 min soft limit
    worker_prefetch_multiplier=1,
    worker_max_tasks_per_child=100,
    task_acks_late=True,
    task_reject_on_worker_lost=True,
    # Retry policy
    task_default_retry_delay=60,
    task_max_retries=3,
    # Queues
    task_default_queue="default",
    task_routes={
        "app.tasks.collection.*": {"queue": "collection"},
        "app.tasks.analysis.*": {"queue": "analysis"},
        "app.tasks.reports.*": {"queue": "reports"},
    },
)

# Periodic task schedule (Celery Beat)
celery_app.conf.beat_schedule = {
    # Market data collection — every 1 min during market hours (9:15-15:30 IST)
    "collect-market-data": {
        "task": "app.tasks.collection.collect_market_data",
        "schedule": 60.0,
        "options": {"queue": "collection"},
    },
    # FII/DII data — every 30 min
    "collect-fii-dii": {
        "task": "app.tasks.collection.collect_fii_dii",
        "schedule": 1800.0,
        "options": {"queue": "collection"},
    },
    # News collection — every 5 min
    "collect-news": {
        "task": "app.tasks.collection.collect_news",
        "schedule": 300.0,
        "options": {"queue": "collection"},
    },
    # BSE announcements — every 15 min
    "collect-bse-announcements": {
        "task": "app.tasks.collection.collect_bse_announcements",
        "schedule": 900.0,
        "options": {"queue": "collection"},
    },
    # Sentiment analysis — every 10 min
    "run-sentiment-analysis": {
        "task": "app.tasks.analysis.run_sentiment_pipeline",
        "schedule": 600.0,
        "options": {"queue": "analysis"},
    },
    # Red flag scan — daily at 18:00 IST (after market close)
    "scan-red-flags": {
        "task": "app.tasks.analysis.scan_red_flags",
        "schedule": crontab(hour=18, minute=0),
        "options": {"queue": "analysis"},
    },
    # Company data refresh — daily at 20:00 IST
    "refresh-company-data": {
        "task": "app.tasks.collection.refresh_company_fundamentals",
        "schedule": crontab(hour=20, minute=0),
        "options": {"queue": "collection"},
    },
    # Shareholding pattern update — weekly Sunday
    "update-shareholding": {
        "task": "app.tasks.collection.update_shareholding_patterns",
        "schedule": crontab(hour=6, minute=0, day_of_week="sunday"),
        "options": {"queue": "collection"},
    },
}

# Auto-discover tasks
celery_app.autodiscover_tasks(["app.tasks"])
