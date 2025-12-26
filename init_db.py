import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.executescript("""
CREATE TABLE IF NOT EXISTS sales (
    order_id INTEGER PRIMARY KEY,
    order_date DATE,
    revenue FLOAT
);

INSERT INTO sales (order_date, revenue) VALUES
('2024-01-10', 50000),
('2024-01-15', 70000),
('2024-02-05', 60000),
('2024-02-18', 90000),
('2024-03-02', 120000),
('2024-03-20', 130000);
""")

conn.commit()
conn.close()

print("✅ database.db created and initialized")
