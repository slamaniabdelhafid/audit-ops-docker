
<p align="center">
  <img src="assets/screenshots/logo.png" width="200">
</p>

<h1 align="center">Audit-ops — AI Booking Verification System</h1>

<p align="center">
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white" alt="Python">
  </a>
  <a href="https://fastapi.tiangolo.com/">
    <img src="https://img.shields.io/badge/FastAPI-005571?logo=fastapi&logoColor=white" alt="FastAPI">
  </a>
  <a href="https://redis.io/">
    <img src="https://img.shields.io/badge/Redis-DC382D?logo=redis&logoColor=white" alt="Redis">
  </a>
  <a href="https://www.postgresql.org/">
    <img src="https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL">
  </a>
  <a href="https://www.docker.com/">
    <img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white" alt="Docker">
  </a>
  <a href="https://nginx.org/">
    <img src="https://img.shields.io/badge/Nginx-009639?logo=nginx&logoColor=white" alt="Nginx">
  </a>
</p>

---

A distributed system that automatically detects errors in hotel booking data
before guests arrive, reducing complaints and compensation costs.

---

## What it does

Hotels use multiple platforms at the same time — booking platforms like SiteMinder
and property management systems like Cloudbeds. These systems often have mismatches
in the booking data (wrong dates, wrong room types, missing services like breakfast
or airport transfer). This system compares the data across platforms, detects the
mismatches, scores the risk using AI, and alerts the hotel manager before the guest
checks in.

---



| # | Container | Image | Port | Role |
|---|-----------|-------|------|------|
| 1 | `postgres` | postgres:16-alpine | 5432 | Stores bookings and detected errors |
| 2 | `redis` | redis:7-alpine | 6379 | Queue for verification jobs |
| 3 | `backend` | python:3.11-slim | 8000 | FastAPI REST API + business logic |
| 4 | `frontend` | nginx:alpine | 3000 | Hotel manager dashboard (HTML) |
| 5 | `nginx` | nginx:alpine | 80 | Reverse proxy — single entry point |



---

## API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/` | API status check |
| GET | `/api/health` | PostgreSQL + Redis health status |
| GET | `/api/bookings` | List all bookings from the database |
| POST | `/api/bookings/verify` | Send a booking to the verification queue |
| GET | `/api/bookings/errors` | List all detected booking errors |

---

## Requirements

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running

---

## How to Run

**1. Clone the repository**
```bash
git clone https://github.com/slamaniabdelhafid/audit-ops-docker.git
cd audit-ops-docker
```

**2. Start all containers**
```bash
docker-compose up --build
```

First run takes 3–5 minutes to download images. When you see:
```
Application startup complete.
```
Everything is ready.

**3. Open in browser**

| URL | What you see |
|-----|-------------|
| `http://localhost` | Hotel manager dashboard |
| `http://localhost:8000/docs` | Interactive API documentation |
| `http://localhost:8000/health` | Services health check |

**4. Stop the system**
```bash
docker-compose down
```

---

## Dashboard Features

- Live booking table with color-coded statuses (verified / error / pending)
- Detected errors table with visual risk score indicators
- Services health panel (PostgreSQL and Redis status)
- One-click verification — sends booking to the Redis queue
- Auto-refresh every 10 seconds

---

## Database Tables

**bookings** — stores all reservations
```
id | guest_name | room_type | check_in | check_out | platform | status
```

**booking_errors** — stores detected mismatches
```
id | booking_id | error_type | description | risk_score | detected_at
```

Sample error types detected by the system:
- `DATE_MISMATCH` — check-in date differs between OTA and PMS
- `ROOM_TYPE_MISMATCH` — room category differs between platforms

---

## Goal

Reduce booking errors and guest complaints by **25–30% within 6 months** by
catching mismatches automatically before the guest arrives — not after.