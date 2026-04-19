from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psycopg2
import os
import redis

app = FastAPI(title="Audit-ops Booking Verification API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_HOST = os.getenv("DB_HOST", "postgres")
DB_NAME = os.getenv("DB_NAME", "auditops")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASS = os.getenv("DB_PASS", "secret")
REDIS_HOST = os.getenv("REDIS_HOST", "redis")


def get_db():
    return psycopg2.connect(
        host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASS
    )


def get_redis():
    return redis.Redis(host=REDIS_HOST, port=6379, decode_responses=True)


@app.get("/")
def root():
    return {"message": "Audit-ops API is running", "status": "ok"}


@app.get("/health")
def health():
    checks = {}
    try:
        conn = get_db()
        conn.close()
        checks["postgres"] = "ok"
    except Exception as e:
        checks["postgres"] = f"error: {e}"
    try:
        r = get_redis()
        r.ping()
        checks["redis"] = "ok"
    except Exception as e:
        checks["redis"] = f"error: {e}"
    return {"status": "healthy", "services": checks}


@app.get("/bookings")
def get_bookings():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM bookings LIMIT 20;")
        rows = cur.fetchall()
        conn.close()
        return {"bookings": rows}
    except Exception as e:
        return {"error": str(e)}


@app.post("/bookings/verify")
def verify_booking(booking_id: int):
    r = get_redis()
    r.lpush("verification_queue", booking_id)
    return {"message": f"Booking {booking_id} sent for verification", "queued": True}


@app.get("/bookings/errors")
def get_errors():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM booking_errors ORDER BY detected_at DESC LIMIT 20;")
        rows = cur.fetchall()
        conn.close()
        return {"errors": rows}
    except Exception as e:
        return {"error": str(e)}
