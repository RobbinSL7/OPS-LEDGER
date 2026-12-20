import csv
from models import TransactionRecord
from pathlib import Path

def parse_amounts(raw_value):


        try:
            return float(raw_value.strip())

        except ValueError:
            return None


           