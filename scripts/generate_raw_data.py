import pandas as pd
from pathlib import Path

raw_dir = Path("data/raw")
raw_dir.mkdir(parents=True, exist_ok=True)

accounts = pd.DataFrame([
    {"account_id": "ACC-101", "customer_name": "Acme Corp",    "account_type": "checking", "country": "FR", "created_at": "2024-01-15"},
    {"account_id": "ACC-102", "customer_name": "Nova Retail",  "account_type": "savings",  "country": "DE", "created_at": "2024-03-10"},
    {"account_id": "ACC-103", "customer_name": "Zenith AI",    "account_type": "checking", "country": "US", "created_at": "2024-06-01"},
    {"account_id": "ACC-104", "customer_name": "Pulse Health", "account_type": "credit",   "country": "FR", "created_at": "2025-01-20"},
])
accounts.to_csv(raw_dir / "accounts.csv", index=False)

transactions = pd.DataFrame([
    {"txn_id": "TXN-001", "account_id": "ACC-101", "txn_date": "2026-12-01", "amount": 1250.50, "currency": "EUR", "txn_type": "credit", "status": "completed", "merchant": "Stripe"},
    {"txn_id": "TXN-002", "account_id": "ACC-101", "txn_date": "2026-12-01", "amount": 320.00,  "currency": "eur", "txn_type": "debit",  "status": "completed", "merchant": "AWS"},
    {"txn_id": "TXN-002", "account_id": "ACC-101", "txn_date": "2026-12-01", "amount": 320.00,  "currency": "eur", "txn_type": "debit",  "status": "completed", "merchant": "AWS"},
    {"txn_id": "TXN-003", "account_id": "ACC-102", "txn_date": "2026-12-02", "amount": 890.00,  "currency": "EUR", "txn_type": "credit", "status": "pending",   "merchant": "Shopify"},
    {"txn_id": "TXN-004", "account_id": "ACC-103", "txn_date": "2026-12-02", "amount": None,    "currency": "USD", "txn_type": "debit",  "status": "failed",    "merchant": "Snowflake"},
    {"txn_id": "TXN-005", "account_id": "ACC-103", "txn_date": "2026-12-03", "amount": 4500.00, "currency": "USD", "txn_type": "credit", "status": "completed", "merchant": "Enterprise Client"},
    {"txn_id": "TXN-006", "account_id": "ACC-104", "txn_date": "2026-12-03", "amount": 150.75,  "currency": "EUR", "txn_type": "debit",  "status": "completed", "merchant": "Datadog"},
])
transactions.to_csv(raw_dir / "transactions.csv", index=False)

print("Generated raw CSVs in data/raw/")
