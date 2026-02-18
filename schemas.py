from fastavro import parse_schema

SCHEMA_V1 = parse_schema({
    "type": "record",
    "name": "TransactionV1",
    "fields": [
        {"name": "id", "type": "string"},
        {"name": "event_time", "type": "string"},
        {"name": "user_email", "type": "string"},
        {"name": "amount", "type": "string"}
    ],
})

SCHEMA_V2 = parse_schema({
    "type": "record",
    "name": "TransactionV2",
    "fields": [
        {"name": "id", "type": "string"},
        {"name": "event_time", "type": "string"},
        {"name": "total_amount", "type": "string"},
        {"name": "currency", "type": "string"}
    ],
})

CANONICAL_READER_SCHEMA = parse_schema({
    "type": "record",
    "name": "CanonicalTransaction",
    "aliases": ["TransactionV1", "TransactionV2"],   # ✅ ADD THIS LINE
    "fields": [
        {"name": "id", "type": "string"},
        {"name": "event_time", "type": "string"},
        {"name": "total_amount", "type": ["null", "string"], "default": None, "aliases": ["amount"]},
        {"name": "user_email", "type": ["null", "string"], "default": None},
        {"name": "currency", "type": ["null", "string"], "default": None},
    ],
})

