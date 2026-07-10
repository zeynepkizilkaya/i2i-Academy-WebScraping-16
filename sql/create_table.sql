CREATE TABLE IF NOT EXISTS books (
    id SERIAL PRIMARY KEY,
    title TEXT UNIQUE,
    price DECIMAL(10,2),
    availability TEXT,
    execution_time TIMESTAMP
);