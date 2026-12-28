import csv
from pathlib import Path
from models import TransactionRecord


def parse_amounts(raw_value):
    try:
        return float(raw_value.strip())
    except ValueError:
        return None


def load_records(fileName):
    records = []
    path = Path(fileName)

    if not path.is_file():
        raise FileNotFoundError(f"File does not exist: {path}")

    with open(fileName, "r") as fileTool:
        reader = csv.DictReader(fileTool)
        for row in reader:
            record_id = row["record_id"].strip()
            department = row["department"].strip()
            service_name = row["service_name"].strip()
            transaction_date = row["transaction_date"].strip()

            raw_amount = row["authorized_amount"]
            authorized_amount = parse_amounts(raw_amount)

            raw_amount = row["actual_amount"]
            actual_amount = parse_amounts(raw_amount)

            record = TransactionRecord(
                record_id=record_id,
                department=department,
                service_name=service_name,
                transaction_date=transaction_date,
                authorized_amount=authorized_amount,
                actual_amount=actual_amount
            )
            records.append(record)

    return records
            



