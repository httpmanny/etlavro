import csv
from fastavro import writer
from schemas import SCHEMA_V1

with open("transactions_v1.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

with open("transactions_v1.avro", "wb") as out:
    writer(out, SCHEMA_V1, rows)

print("Created transactions_v1.avro")


