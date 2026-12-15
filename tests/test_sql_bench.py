import unittest

from sql_bench.evaluator import evaluate_text_to_sql


class TestSqlBench(unittest.TestCase):
    def test_text_to_sql_execution_match_and_readonly_guard(self):
        schema = "CREATE TABLE orders (id INT, status TEXT, total REAL);"
        seed = "INSERT INTO orders VALUES (1, 'paid', 50.0), (2, 'refunded', 20.0), (3, 'paid', 30.0);"
        ok = evaluate_text_to_sql(schema, seed, "SELECT SUM(total) FROM orders WHERE status = 'paid';", "SELECT SUM(total) FROM orders WHERE status = 'paid';")
        self.assertTrue(ok["passed"])

        blocked = evaluate_text_to_sql(schema, seed, "DROP TABLE orders;", "SELECT 1;")
        self.assertFalse(blocked["passed"])


if __name__ == "__main__":
    unittest.main()
