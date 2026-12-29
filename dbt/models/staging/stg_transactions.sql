WITH deduplicated AS (
    SELECT
        *,
        ROW_NUMBER() OVER (PARTITION BY txn_id ORDER BY txn_date) AS rn
    FROM {{ source('raw', 'transactions') }}
)

SELECT
    txn_id,
    account_id,
    CAST(txn_date AS DATE) AS txn_date,
    CAST(amount AS DOUBLE) AS amount,
    UPPER(currency) AS currency,
    LOWER(txn_type) AS txn_type,
    LOWER(status) AS status,
    merchant
FROM deduplicated
WHERE rn = 1