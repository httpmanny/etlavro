import sys
from fastavro import reader
from schemas import CANONICAL_READER_SCHEMA

ORDER = ["id", "event_time", "total_amount", "user_email", "currency"]

if len(sys.argv) != 2:
    raise SystemExit("Usage: uv run python unified_reader.py <avro_file>")

file = sys.argv[1]

print(",".join(ORDER))

with open(file, "rb") as f:
    for rec in reader(f, reader_schema=CANONICAL_READER_SCHEMA):
        row = ["" if rec.get(k) is None else str(rec.get(k)) for k in ORDER]
        print(",".join(row))
