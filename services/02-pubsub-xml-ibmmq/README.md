# Service 2: PubSub XML to IBM MQ

Flask service that subscribes to Google Cloud Pub/Sub, validates incoming XML messages, and forwards them to IBM MQ.

## Setup

```bash
cp .env.example .env
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

Set `IBM_MQ_MOCK_MODE=true` for local development without an IBM MQ instance.

## Environment Variables

| Variable | Description |
|----------|-------------|
| `GCP_PROJECT_ID` | Google Cloud project ID |
| `PUBSUB_SUBSCRIPTION` | Pub/Sub subscription name |
| `IBM_MQ_HOST` | IBM MQ host |
| `IBM_MQ_PORT` | IBM MQ port |
| `IBM_MQ_QUEUE_MANAGER` | Queue manager name |
| `IBM_MQ_CHANNEL` | Channel name |
| `IBM_MQ_QUEUE` | Target queue |
| `IBM_MQ_MOCK_MODE` | Set `true` to skip real MQ connection |
