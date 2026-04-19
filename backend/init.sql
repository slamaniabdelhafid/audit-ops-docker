CREATE TABLE IF NOT EXISTS bookings (
    id          SERIAL PRIMARY KEY,
    guest_name  VARCHAR(100) NOT NULL,
    room_type   VARCHAR(50),
    check_in    DATE,
    check_out   DATE,
    platform    VARCHAR(50),
    status      VARCHAR(20) DEFAULT 'pending',
    created_at  TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS booking_errors (
    id          SERIAL PRIMARY KEY,
    booking_id  INTEGER REFERENCES bookings(id),
    error_type  VARCHAR(100),
    description TEXT,
    risk_score  FLOAT DEFAULT 0.0,
    detected_at TIMESTAMP DEFAULT NOW()
);

INSERT INTO bookings (guest_name, room_type, check_in, check_out, platform, status) VALUES
('Иван Петров',    'Deluxe',  '2025-06-01', '2025-06-05', 'SiteMinder', 'verified'),
('Anna Schmidt',   'Suite',   '2025-06-10', '2025-06-12', 'Cloudbeds',  'error'),
('Ali Hassan',     'Standard','2025-06-15', '2025-06-18', 'SiteMinder', 'pending'),
('Maria Lopez',    'Deluxe',  '2025-06-20', '2025-06-22', 'Cloudbeds',  'verified'),
('Chen Wei',       'Suite',   '2025-07-01', '2025-07-05', 'SiteMinder', 'error');

INSERT INTO booking_errors (booking_id, error_type, description, risk_score) VALUES
(2, 'DATE_MISMATCH',    'Check-in date differs between OTA and PMS by 1 day', 0.85),
(5, 'ROOM_TYPE_MISMATCH','Suite requested but Standard assigned in PMS',        0.92);
