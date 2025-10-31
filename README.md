# 💾 Database-Performance-Toolkit

Small, professional Python utilities to demonstrate measuring and improving SQL query performance.
This repo uses `sqlite3` for a dependency-free demo; you can adapt it for Oracle / PostgreSQL / MySQL.

## Included File
- `query_analyzer.py` — measures execution time of supplied SQL statements and prints basic stats.

## Quick Start
1. Install Python 3.8+ (recommended).
2. Run the demo (no external DB required; uses an in-memory sqlite DB):
   ```bash
   python query_analyzer.py
   ```

## How to adapt for other DBs
- Replace the `sqlite3` connection code with a connector for your DB (e.g., `cx_Oracle`, `psycopg2`).
- Keep the timing and explainability code when profiling.

---

**Author:** George Kurian (Subinmeister)
