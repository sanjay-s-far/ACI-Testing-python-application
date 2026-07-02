# Service 1: DB Scheduler to PubSub (XML)

Django service that periodically fetches pending order records from PostgreSQL, converts them to XML, and publishes to Google Cloud Pub/Sub.

## Setup

```bash
cp .env.example .env
pip install -r requirements.txt
python manage.py migrate
```

## Run

```bash
python manage.py run_scheduler
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `DB_HOST` | PostgreSQL host |
| `DB_NAME` | Database name |
| `DB_USER` | Database user |
| `DB_PASSWORD` | Database password |
| `GCP_PROJECT_ID` | Google Cloud project ID |
| `PUBSUB_TOPIC` | Pub/Sub topic name |
| `SCHEDULER_INTERVAL_MINUTES` | Poll interval (default: 5) |
| `SCHEDULER_BATCH_SIZE` | Max records per batch (default: 100) |
