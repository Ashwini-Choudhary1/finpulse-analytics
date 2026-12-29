SELECT
    account_id,
    customer_name,
    LOWER(account_type) AS account_type,
    UPPER(country) AS country,
    CAST(created_at AS DATE) AS created_at
FROM {{ source('raw', 'accounts') }}