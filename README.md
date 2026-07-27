# ForgeBench

> A Python performance engineering laboratory for exploring backend architectures.

ForgeBench is an open-source learning project where I compare different backend architectures under load using the same API, the same workload, and the same observability stack.

The goal is not to find "the fastest database", but to understand the trade-offs between different persistence and messaging models.

## Motivation

After spending several years building backend and AI systems professionally, I wanted a project that allowed me to intentionally study backend engineering fundamentals again:

- FastAPI
- Python performance
- PostgreSQL
- MongoDB
- Event-driven architecture
- Kafka-compatible messaging
- Observability
- Performance engineering
- Load testing

Rather than reading about these topics, I want to generate my own measurements and document the results.

Everything in this repository is built in public.

---

## Architectures

### 1. PostgreSQL

```
FastAPI
    │
Repository
    │
PostgreSQL
```

Traditional OLTP application.

---

### 2. MongoDB

```
FastAPI
    │
Repository
    │
MongoDB
```

Document-oriented persistence.

---

### 3. Event Driven

```
FastAPI
    │
Producer
    │
Redpanda (Kafka API)
    │
Consumer
    │
ClickHouse
```

Asynchronous event ingestion and analytical storage.

---

## Technology

- Python 3.13+
- FastAPI
- Pydantic v2
- PostgreSQL
- MongoDB
- Redpanda
- ClickHouse
- Locust
- Prometheus
- Grafana
- Docker Compose

---

## Questions I want to answer

- How much throughput can each architecture sustain?
- Where does latency come from?
- What becomes CPU bound?
- What becomes IO bound?
- How does memory usage evolve?
- What happens under burst traffic?
- How much does async help?
- Which optimizations actually matter?

---

## Repository Status

🚧 Early development

The project is intentionally built incrementally.

Every commit should leave the repository in a working state.

---

## Philosophy

This repository is a learning journal.

Every benchmark should be reproducible.

Every optimization should be measurable.

If a conclusion isn't backed by metrics, it isn't a conclusion.

---

Contributions, ideas and discussions are always welcome.
