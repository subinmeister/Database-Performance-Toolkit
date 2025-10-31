"""query_analyzer.py
Simple, professional demo that creates a sample in-memory SQLite database,
runs a few queries, measures execution time and prints a short report.
"""
import sqlite3
import time

def time_query(cursor, sql, params=None):
    start = time.perf_counter()
    if params:
        cursor.execute(sql, params)
    else:
        cursor.execute(sql)
    # fetch to ensure execution completes
    rows = cursor.fetchall()
    elapsed = (time.perf_counter() - start) * 1000.0  # ms
    return elapsed, rows

def main():
    conn = sqlite3.connect(':memory:')
    cur = conn.cursor()
    # Create a sample table and populate with data
    cur.execute('CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)')
    users = [(f'User{i}', 20 + (i % 30)) for i in range(1, 5001)]
    cur.executemany('INSERT INTO users (name, age) VALUES (?, ?)', users)
    conn.commit()

    # Sample queries to profile
    queries = [
        ("Select all rows (not recommended in production)", "SELECT * FROM users"),
        ("Select filtered rows", "SELECT * FROM users WHERE age > 40"),
        ("Aggregate query", "SELECT age, COUNT(*) FROM users GROUP BY age")
    ]

    print("\nDatabase Query Performance Report (times in ms)\n")
    for desc, sql in queries:
        elapsed, rows = time_query(cur, sql)
        print(f"- {desc}: {elapsed:.2f} ms, returned {len(rows)} rows")

    cur.close()
    conn.close()

if __name__ == '__main__':
    main()
