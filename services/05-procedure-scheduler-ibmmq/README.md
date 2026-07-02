# Service 5: Procedure Scheduler to IBM MQ

Django service that runs every 20 minutes, calls a stored procedure to update order statuses, and publishes the results to IBM MQ.

## Setup

```bash
cp .env.example .env
pip install -r requirements.txt
python manage.py migrate
psql -f sql/sp_process_pending_orders.sql
```

## Run

```bash
python manage.py run_procedure_scheduler
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `STORED_PROCEDURE_NAME` | Stored procedure to call (default: `sp_process_pending_orders`) |
| `SCHEDULER_INTERVAL_MINUTES` | Interval in minutes (default: 20) |
| `IBM_MQ_*` | IBM MQ connection settings |
| `IBM_MQ_MOCK_MODE` | Set `true` for local dev without MQ |
