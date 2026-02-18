from fastavro import reader

with open("transactions_v1.avro", "rb") as f:
    for record in reader(f):
        print(record)
