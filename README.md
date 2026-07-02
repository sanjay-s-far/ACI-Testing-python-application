# ACI Testing Python Applications

Sample integration services built with **Django** and **Flask**, each deployed as an independent microservice.

## Services Overview

| # | Service | Framework | Description |
|---|---------|-----------|-------------|
| 1 | [01-db-scheduler-pubsub](services/01-db-scheduler-pubsub/) | Django | Scheduler: DB → XML → Google Pub/Sub |
| 2 | [02-pubsub-xml-ibmmq](services/02-pubsub-xml-ibmmq/) | Flask | Pub/Sub XML consumer → IBM MQ publisher |
| 3 | [03-order-api-pubsub](services/03-order-api-pubsub/) | Flask | REST Order API (JSON) → Google Pub/Sub |
| 4 | [04-controlm-re-status-updater](services/04-controlm-re-status-updater/) | Django | Control-M CLI: RE status records → API update |
| 5 | [05-procedure-scheduler-ibmmq](services/05-procedure-scheduler-ibmmq/) | Django | Every 20 min: stored procedure → IBM MQ |
| 6 | [06-ftp-orders-oracle](services/06-ftp-orders-oracle/) | Flask | FTP `ORDERS*.xml` → Oracle database |

## Architecture

```
┌─────────────────┐     XML      ┌──────────────────┐     XML      ┌─────────┐
│ 01 DB Scheduler │─────────────▶│ 02 PubSub→IBM MQ │─────────────▶│ IBM MQ  │
│    (Django)     │   Pub/Sub    │     (Flask)      │              └─────────┘
└─────────────────┘              └──────────────────┘

┌─────────────────┐    JSON      ┌──────────────────┐
│ 03 Order API    │─────────────▶│ Google Pub/Sub   │
│    (Flask)      │   Pub/Sub    └──────────────────┘
└─────────────────┘

┌─────────────────┐              ┌──────────────────┐
│ 04 Control-M    │─────────────▶│ External REST API│
│    (Django CLI) │   HTTP PUT   └──────────────────┘
└─────────────────┘

┌─────────────────┐   20 min     ┌─────────┐
│ 05 Proc Scheduler│─────────────▶│ IBM MQ  │
│    (Django)     │  stored proc   └─────────┘
└─────────────────┘

┌─────────────────┐  ORDERS*.xml ┌──────────────────┐
│ 06 FTP Oracle   │─────────────▶│ Oracle Database  │
│    (Flask)      │              └──────────────────┘
└─────────────────┘
```

## Quick Start

Each service is self-contained with its own `requirements.txt`, `.env.example`, `Dockerfile`, and `README.md`.

### Run a single service locally

```bash
cd services/03-order-api-pubsub
cp .env.example .env
pip install -r requirements.txt
python app.py
```

### Run with Docker Compose

```bash
docker compose up --build
```

Services without external dependencies (Pub/Sub, IBM MQ, Oracle, FTP) run in **mock mode** when credentials are not configured.

## Service Details

### 1. DB Scheduler → Pub/Sub (Django)

Polls PostgreSQL for pending orders, serializes to XML, publishes to Pub/Sub.

```bash
cd services/01-db-scheduler-pubsub
python manage.py migrate
python manage.py run_scheduler
```

### 2. Pub/Sub XML → IBM MQ (Flask)

Subscribes to Pub/Sub, validates XML, forwards to IBM MQ queue.

```bash
cd services/02-pubsub-xml-ibmmq
python app.py
```

### 3. Order API → Pub/Sub (Flask)

```bash
curl -X POST http://localhost:5002/api/v1/orders \
  -H "Content-Type: application/json" \
  -d '{"order_id":"ORD-001","customer_id":"C1","customer_name":"Acme","items":[{"product_code":"P1","quantity":1,"unit_price":"9.99"}]}'
```

### 4. Control-M RE Status Updater (Django)

Designed as a Control-M job command:

```bash
cd services/04-controlm-re-status-updater
python manage.py migrate
python manage.py process_re_status
```

### 5. Procedure Scheduler → IBM MQ (Django)

Runs stored procedure every 20 minutes, publishes status to IBM MQ.

```bash
cd services/05-procedure-scheduler-ibmmq
python manage.py migrate
python manage.py run_procedure_scheduler
```

### 6. FTP Orders → Oracle (Flask)

Reads `ORDERS*.xml` from FTP, upserts into Oracle.

```bash
cd services/06-ftp-orders-oracle
python app.py
```

## Configuration

All services use environment variables. Copy `.env.example` to `.env` in each service directory and update values for your environment.

| Integration | Env Variables |
|-------------|---------------|
| PostgreSQL | `DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` |
| Google Pub/Sub | `GCP_PROJECT_ID`, `PUBSUB_TOPIC`, `PUBSUB_SUBSCRIPTION` |
| IBM MQ | `IBM_MQ_HOST`, `IBM_MQ_PORT`, `IBM_MQ_QUEUE_MANAGER`, `IBM_MQ_QUEUE` |
| Oracle | `ORACLE_DSN`, `ORACLE_USER`, `ORACLE_PASSWORD` |
| FTP | `FTP_HOST`, `FTP_USER`, `FTP_PASSWORD`, `FTP_REMOTE_DIR` |

Set `IBM_MQ_MOCK_MODE=true` to run without a live IBM MQ instance during development.
