# Service 3: Order API to PubSub (JSON)

Flask REST API that accepts order payloads as JSON and publishes them to Google Cloud Pub/Sub.

## Setup

```bash
cp .env.example .env
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

## API

### POST /api/v1/orders

```json
{
  "order_id": "ORD-001",
  "customer_id": "CUST-100",
  "customer_name": "Acme Corp",
  "items": [
    {"product_code": "PROD-A", "quantity": 2, "unit_price": "29.99"}
  ],
  "currency": "USD",
  "notes": "Rush delivery"
}
```

Response `202 Accepted`:

```json
{
  "status": "accepted",
  "order_id": "ORD-001",
  "message_id": "1234567890"
}
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `GCP_PROJECT_ID` | Google Cloud project ID |
| `PUBSUB_TOPIC` | Pub/Sub topic name |
| `FLASK_PORT` | HTTP port (default: 5002) |
