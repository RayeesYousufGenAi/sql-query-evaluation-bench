# Interview Preparation — `sql-query-evaluation-bench`

- **Category:** Data Analytics and Research
- **Target Role:** Data Analyst / SQL Evaluator
- **Problem Solved:** Executes candidate SQL against an isolated in-memory SQLite schema and compares results to gold queries while enforcing read-only `SELECT` statements.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
