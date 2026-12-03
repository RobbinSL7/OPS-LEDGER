class TransactionRecord:

    def __init__(self, record_id, service_name, actual_amount, department, authorized_amount, transaction_date):
        self.record_id = record_id
        self.service_name = service_name
        self.actual_amount = actual_amount
        self.department = department
        self.authorized_amount = authorized_amount
        self.transaction_date = transaction_date
        self.status = "Pending"
        self.flags = []
        self.test = []


    def __str__(self):
        return f"{self.service_name}: {self.actual_amount} (Authorized: {self.authorized_amount}) - Status: {self.status}, Flags: {', '.join(self.flags)}"