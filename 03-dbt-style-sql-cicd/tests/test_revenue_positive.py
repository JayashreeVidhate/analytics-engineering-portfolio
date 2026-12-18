"""PyTest unit test: revenue must be positive in staging."""
import duckdb

def test_revenue_positive():
    con = duckdb.connect()
    con.execute("""
        CREATE TABLE sales AS SELECT * FROM (VALUES
            (1, DATE '2025-01-01', 'PRD1', 'DE-N', 10, 5.00),
            (2, DATE '2025-01-02', 'PRD1', 'DE-S', 5,  5.00)
        ) t(sale_id, sale_date, product_code, region_code, quantity, unit_price)
    """)
    result = con.execute("SELECT MIN(quantity * unit_price) FROM sales").fetchone()[0]
    assert result > 0, "Revenue should always be positive"
