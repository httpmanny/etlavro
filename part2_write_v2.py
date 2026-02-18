import csv
from fastavro import writer
from schemas import SCHEMA_V2

with open("transactions_v2.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

with open("transactions_v2.avro", "wb") as out:
    writer(out, SCHEMA_V2, rows)

print("Created transactions_v2.avro")
