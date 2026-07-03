<!-- ACI:BEGIN -->
# Architecture: 06-ftp-orders-oracle

**Service path:** `services/06-ftp-orders-oracle/arch`  
**Repository:** sanjay-s-far/ACI-Testing-python-application  
**Language:** docker  
**Generated:** 2026-07-03T04:11:32.515400+00:00

## Service Purpose

This repository contains 70 files and uses Python with SQL methods for application testing.

## Workflows

- `shutdown_scheduler` → `exit`
- `shutdown_scheduler` → `shutdown`
- `start_scheduler` → `Config`
- `start_scheduler` → `add_job`
- `start_scheduler` → `start`
- `start_scheduler` → `info`
- `start_scheduler` → `getLogger`
- `health` → `route`
- `health` → `jsonify`
- `trigger_process` → `route`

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

- Modules: 8
- Classes: 4
- Methods: 17
- API endpoints: 0
- Average complexity: 2.24
<!-- ACI:END -->
