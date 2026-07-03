<!-- ACI:BEGIN -->
# Architecture: sanjay-s-far/ACI-Testing-python-application

**Project:** services/04-controlm-re-status-updater  
**Language:** docker  
**Generated:** 2026-07-03T03:04:13.629138+00:00

## Service Purpose

This repository contains 70 files and 58 methods written primarily in Python. The main programming language used is Python, with an additional use of SQL for database interactions.

## Workflows

- `main` → `setdefault`
- `main` → `execute_from_command_line`
- `main` → `ImportError`
- `update_status` → `put`
- `update_status` → `raise_for_status`
- `update_status` → `json`
- `update_status` → `warning`
- `process_re_status_records` → `StatusApiClient`
- `process_re_status_records` → `list`
- `process_re_status_records` → `info`

## Layers

- **Domain / Service** — business logic and orchestration
- **Infrastructure** — persistence, messaging, and external integrations

## REST APIs

No REST endpoints detected.

## Database

**Tables referenced:** `processed_orders`
**SQL artifacts:** 7 files/queries detected

## Messaging

**Brokers:** pubsub

## Schedulers

- `services/06-ftp-orders-oracle/app.py`
- `services/05-procedure-scheduler-ibmmq/proc_scheduler/management/commands/run_procedure_scheduler.py`
- `services/01-db-scheduler-pubsub/scheduler/management/commands/run_scheduler.py`

## Dependency Injection

No dependency injection patterns detected.

## Security

- Environment secrets configured: DB_PASSWORD, DJANGO_SECRET_KEY, FTP_PASSWORD, IBM_MQ_PASSWORD, ORACLE_PASSWORD, TARGET_API_TOKEN

## Technology Stack

- **Languages:** python, sql
- **Package managers:** pip

## Metrics

- Modules: 16
- Classes: 5
- Methods: 7
- API endpoints: 0
- Average complexity: 2.29
<!-- ACI:END -->
