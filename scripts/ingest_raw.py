import duckdb

con = duckdb.connect("finpulse.duckdb")
con.execute("CREATE SCHEMA IF NOT EXISTS raw;")
con.execute("CREATE OR REPLACE TABLE raw.accounts AS SELECT * FROM read_csv_auto('data/raw/accounts.csv');")
con.execute("CREATE OR REPLACE TABLE raw.transactions AS SELECT * FROM read_csv_auto('data/raw/transactions.csv');")

print("raw.accounts count:", con.execute("SELECT COUNT(*) FROM raw.accounts").fetchone()[0])
print("raw.transactions count:", con.execute("SELECT COUNT(*) FROM raw.transactions").fetchone()[0])
con.close()
