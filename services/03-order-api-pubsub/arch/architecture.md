<!-- ACI:BEGIN -->
# Architecture: 03-order-api-pubsub

**Service path:** `services/03-order-api-pubsub/arch`  
**Repository:** sanjay-s-far/ACI-Testing-python-application  
**Language:** docker  
**Generated:** 2026-07-03T04:11:32.483655+00:00

## Service Purpose

This repository contains 70 files and uses Python with SQL methods for application testing.

## Workflows

- `health` → `route`
- `health` → `jsonify`
- `create_order` → `route`
- `create_order` → `load`
- `create_order` → `publish_order`
- `create_order` → `get_json`
- `create_order` → `jsonify`
- `create_order` → `exception`
- `create_order` → `str`
- `__init__` → `Config`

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

- Modules: 6
- Classes: 4
- Methods: 5
- API endpoints: 0
- Average complexity: 1.8
<!-- ACI:END -->
