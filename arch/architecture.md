<!-- ACI:BEGIN -->
# Architecture: sanjay-s-far/ACI-Testing-python-application

**Project:** .  
**Language:** docker  
**Generated:** 2026-07-03T03:04:13.635653+00:00

## Service Purpose

This repository contains 70 files and 58 methods written primarily in Python. The main programming language used is Python, with an additional use of SQL for database interactions.

## Workflows

No explicit sequence flows were detected from call graph analysis.

## Layers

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

- Modules: 0
- Classes: 0
- Methods: 0
- API endpoints: 0
- Average complexity: 0.0
<!-- ACI:END -->
