import csv, sqlite3

rows = list(csv.DictReader(open("practice-data.csv")))
db = sqlite3.connect(":memory:")
db.executescript("""
PRAGMA foreign_keys = ON;
CREATE TABLE customers(customer_id TEXT PRIMARY KEY);
CREATE TABLE products(product_id TEXT PRIMARY KEY);
CREATE TABLE orders(order_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES customers,
  product_id TEXT NOT NULL REFERENCES products,
  quantity INTEGER NOT NULL CHECK(quantity > 0),
  price INTEGER NOT NULL CHECK(price >= 0),
  status TEXT NOT NULL);
""")
for r in rows:
    db.execute("INSERT OR IGNORE INTO customers VALUES(?)", (r["customer_id"],))
    db.execute("INSERT OR IGNORE INTO products VALUES(?)", (r["product_id"],))
    db.execute("INSERT INTO orders VALUES(:order_id,:customer_id,:product_id,:quantity,:price,:status)", r)

queries = [q.strip() for q in open("queries.sql").read().split(";") if q.strip()]
results = []
with open("query-results.txt", "w") as out:
    for q in queries:
        cur = db.execute(q)
        data = cur.fetchall()
        results.append(data)
        out.write(q.splitlines()[0] + "\n" + ",".join(d[0] for d in cur.description) + "\n")
        out.writelines(",".join(map(str, row)) + "\n" for row in data)
        out.write("\n")

# Expected values come directly from the CSV, not from SQL
total = sum(int(r["quantity"]) * int(r["price"]) for r in rows)
closed = sum(int(r["quantity"]) * int(r["price"]) for r in rows if r["status"] == "closed")
checks = [
    ("Join keeps every order", len(rows), len(results[0]), "Q1 row count"),
    ("Customer totals match CSV total", total, sum(x[2] for x in results[1]), "Q2 revenue sum"),
    ("Product totals match CSV total", total, sum(x[2] for x in results[2]), "Q3 revenue sum"),
    ("Status totals match CSV total", total, sum(x[2] for x in results[3]), "Q4 revenue sum"),
    ("Closed revenue matches CSV", closed, sum(x[1] for x in results[4]), "Q5 revenue sum"),
]
with open("validation-results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["case", "expected", "observed", "evidence", "result"])
    for c in checks:
        w.writerow([*c, "PASS" if c[1] == c[2] else "FAIL"])
