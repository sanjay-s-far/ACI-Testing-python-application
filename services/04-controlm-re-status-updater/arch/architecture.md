<!-- ACI:BEGIN -->
# Architecture: 04-controlm-re-status-updater

**Service path:** `services/04-controlm-re-status-updater/arch`  
**Repository:** sanjay-s-far/ACI-Testing-python-application  
**Language:** docker  
**Generated:** 2026-07-03T04:11:32.506306+00:00

## Service Purpose

This repository contains 70 files and uses Python with SQL methods for application testing.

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

No schedulers detected.

## Dependency Injection

No dependency injection patterns detected.

## Security

- Environment secrets configured: DB_PASSWORD, DJANGO_SECRET_KEY, FTP_PASSWORD, IBM_MQ_PASSWORD, ORACLE_PASSWORD, TARGET_API_TOKEN

## Technology Stack

- **Service language:** docker
- **Repository languages:** python, sql
- **Package managers:** pip

## Metrics

- Modules: 16
- Classes: 5
- Methods: 7
- API endpoints: 0
- Average complexity: 2.29
<!-- ACI:END -->
