# File Storage Service

A FastAPI microservice that stores uploaded files in MinIO and keeps their metadata in Cassandra. It is part of the EST Salé Digital Workspace (ENT) project and serves the file upload and file listing features of the companion frontend.

## Features

- **File upload** (`POST /upload`): stores the file in a MinIO bucket under a unique name (`<uuid>_<filename>`) and saves its metadata (filename, URL, description, uploader ID, upload date) in Cassandra.
- **File listing** (`GET /files`): returns the metadata of all uploaded files, including the MinIO URL used for downloads.
- **Users by role** (`GET /users?role=...`): returns sample student, teacher and admin users from an in-memory list (placeholder data).
- Automatic creation of the MinIO bucket, the Cassandra keyspace (`filestorage`) and the `files` table on startup, with connection retries for Cassandra.
- CORS enabled for all origins so a browser frontend can call the API.

## Tech Stack

- Python 3.11
- FastAPI and Uvicorn
- MinIO (object storage) with the `minio` Python client
- Apache Cassandra (`cassandra-driver`)
- Docker and Docker Compose

## Project Structure

```
app/
├── main.py              # FastAPI app, CORS, routers
├── api/
│   ├── files.py         # /upload and /files endpoints
│   └── users.py         # /users endpoint (sample data)
├── cassandra_client.py  # Connection, schema creation, metadata queries
└── minio_client.py      # MinIO client and bucket creation
Dockerfile
docker-compose.yml       # MinIO, Cassandra and the FastAPI service
requirements.txt
```

## Getting Started

### Prerequisites

- Docker and Docker Compose

### Run with Docker Compose

```bash
docker compose build
docker compose up
```

This starts:

| Service | URL |
| --- | --- |
| FastAPI service | `http://localhost:8000` (interactive docs at `/docs`) |
| MinIO API | `http://localhost:9000` |
| MinIO console | `http://localhost:9001` |
| Cassandra | `localhost:9042` |

The API waits for Cassandra's health check before starting, which can take a minute on the first run.

### Configuration

| Variable | Description | Default |
| --- | --- | --- |
| `CASSANDRA_HOST` | Cassandra host | `cassandra` |
| `MINIO_ENDPOINT` | MinIO host and port | `minio:9000` |
| `MINIO_ROOT_USER` / `MINIO_ROOT_PASSWORD` | MinIO credentials | set in `docker-compose.yml` |
| `MINIO_BUCKET` | Bucket name | `files` |

Change the MinIO root credentials in `docker-compose.yml` before using the stack anywhere other than your own machine.

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Health message |
| `POST` | `/upload` | Upload a file (`multipart/form-data` fields: `file`, `description`, `uploader_id`); returns `url` and `filename` |
| `GET` | `/files` | List file metadata: `file_id`, `filename`, `url`, `description`, `uploader_id`, `upload_date` |
| `GET` | `/users?role=student\|teacher\|admin` | List sample users with the given role |
| `GET` | `/test-upload-visible` | Simple check that the files router is loaded |

### Examples

```bash
curl -X POST http://localhost:8000/upload \
  -F "file=@report.pdf" \
  -F "description=Course notes" \
  -F "uploader_id=teacher_001"

curl http://localhost:8000/files
```

The returned URLs point directly to MinIO (`http://localhost:9000/<bucket>/<object>`); to open them from a browser, the bucket must allow anonymous read access, which you can configure in the MinIO console.
