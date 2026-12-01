class Ledger:
    def __init__(self):
        self.ledger = []
    
    def add_transaction_to_ledger(self, transaction):
        """
        Add a transaction to the ledger. 

        Transaction is in the form of: (sender address, receiver address, amount)
        """
        self.ledger.append(transaction)

    def return_ledger(self):
        """
        Returns the whole ledger for ledger display purposes.
        """
        return self.ledger.copy()