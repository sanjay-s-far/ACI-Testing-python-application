# Service 4: Control-M RE Status Updater

Django management command designed to be triggered by Control-M. Queries the database for records with `RE` status and updates them via an external REST API.

## Setup

```bash
cp .env.example .env
pip install -r requirements.txt
python manage.py migrate
```

## Run (Control-M command)

```bash
python manage.py process_re_status
```

Dry run (count only):

```bash
python manage.py process_re_status --dry-run
```

## Control-M Job Definition

| Field | Value |
|-------|-------|
| Command | `python /app/manage.py process_re_status` |
| Run As | service account user |
| On Success | exit 0 |
| On Failure | exit 1 (retries failed records remain in RE status) |

## Environment Variables

| Variable | Description |
|----------|-------------|
| `DB_HOST` | PostgreSQL host |
| `TARGET_API_URL` | Status update API base URL |
| `TARGET_API_TOKEN` | Bearer token for API auth |
| `TARGET_STATUS_VALUE` | Status to pick (default: `RE`) |
| `BATCH_SIZE` | Max records per run (default: 50) |
