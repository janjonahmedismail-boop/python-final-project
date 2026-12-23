class Expense:
    def __init__(self, title, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
 
        self.title = title
        self.amount = amount
 
    def __str__(self):
        return f"{self.title} - {self.amount} EGP"
 
    def to_dict(self):
        return {
            "title": self.title,
            "amount": self.amount
        }
