# Service 6: FTP Orders XML to Oracle

Flask service that connects to an FTP server, reads files matching `ORDERS*.xml`, parses the XML content, and upserts records into an Oracle database.

## Setup

```bash
cp .env.example .env
pip install -r requirements.txt
sqlplus orders_user/password@ORCL @sql/create_orders_table.sql
```

## Run

```bash
python app.py
```

Manual trigger:

```bash
curl -X POST http://localhost:5003/api/v1/process
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `FTP_HOST` | FTP server hostname |
| `FTP_REMOTE_DIR` | Remote directory to scan |
| `FTP_FILE_PATTERN` | File glob pattern (default: `ORDERS*.xml`) |
| `ORACLE_DSN` | Oracle connection string |
| `ORACLE_USER` | Oracle username |
| `ORACLE_PASSWORD` | Oracle password |
| `SCHEDULER_INTERVAL_MINUTES` | Poll interval (default: 10) |
