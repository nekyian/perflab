# ForgeBench Roadmap

This project follows one simple rule:

> Build the system in layers.

Each phase should end with a working application before moving to the next one.

---

# Phase 1 — Infrastructure

Goal:

Create a reproducible local environment.

## Deliverables

- Docker Compose
- PostgreSQL
- MongoDB
- Redpanda
- ClickHouse
- Prometheus
- Grafana

Success criteria

- `docker compose up`
- every container healthy
- persistent volumes
- isolated Docker network

---

# Phase 2 — Project Skeleton

Goal

Create a production-quality Python project.

## Deliverables

- package structure
- configuration
- dependency management
- logging
- settings
- linting
- formatting

Success criteria

Application starts without business logic.

---

# Phase 3 — Vertical Slice

Goal

Implement one complete request.

```
HTTP
 ↓
FastAPI
 ↓
Service
 ↓
Repository
 ↓
Database
```

Success criteria

One endpoint works end-to-end.

---

# Phase 4 — Backend Features

Goal

Complete the API.

## Deliverables

- CRUD
- validation
- repositories
- Kafka producer
- Kafka consumer
- ClickHouse ingestion
- error handling

---

# Phase 5 — Testing

Goal

Build confidence.

## Deliverables

- unit tests
- integration tests
- API tests
- smoke tests

---

# Phase 6 — Observability

Goal

Understand the runtime behavior.

## Deliverables

- Prometheus metrics
- dashboards
- structured logging
- health checks

Questions

- CPU usage?
- Memory usage?
- Request latency?
- Database latency?

---

# Phase 7 — Performance Engineering

Goal

Generate reproducible benchmarks.

Experiments

- PostgreSQL vs MongoDB
- PostgreSQL vs Event Driven
- sync vs async
- connection pools
- uvloop
- workers
- indexes
- serialization
- payload size
- batch size

Outputs

- graphs
- dashboards
- benchmark reports
- conclusions

---

# Stretch Goals

- Redis
- Elasticsearch
- DuckDB
- OpenTelemetry
- Jaeger
- Kubernetes
- GitHub Actions
- k6 comparison
- Chaos experiments
- Horizontal scaling
- ARM vs x86 benchmarks

---

# Rules

1. Every commit should compile.
2. Every benchmark must be reproducible.
3. One variable changes at a time.
4. Measure before optimizing.
5. Document every experiment.
6. Keep the code clean enough that future-me enjoys reading it.

