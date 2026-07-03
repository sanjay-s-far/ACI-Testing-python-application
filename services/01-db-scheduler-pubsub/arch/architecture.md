<!-- ACI:BEGIN -->
# Architecture: 01-db-scheduler-pubsub

**Service path:** `services/01-db-scheduler-pubsub/arch`  
**Repository:** sanjay-s-far/ACI-Testing-python-application  
**Language:** docker  
**Generated:** 2026-07-03T04:11:32.499513+00:00

## Service Purpose

This repository contains 70 files and uses Python with SQL methods for application testing.

## Workflows

- `main` → `setdefault`
- `main` → `execute_from_command_line`
- `main` → `ImportError`
- `build_order_xml` → `Element`
- `build_order_xml` → `set`
- `build_order_xml` → `tostring`
- `build_order_xml` → `SubElement`
- `build_order_xml` → `str`
- `_get_publisher` → `PublisherClient`
- `publish_xml` → `_get_publisher`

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

- Modules: 17
- Classes: 5
- Methods: 8
- API endpoints: 0
- Average complexity: 2.0
<!-- ACI:END -->
