class Transaction:
    def __init__(self, sender, receiver, amount, timestamp):
        self._sender = sender
        self._receiver = receiver
        self._amount = amount
        self._timestamp = timestamp

    def __repr__(self):
        return f"Transaction({self._sender}, {self._receiver}, {self._amount}, {self._timestamp})"

    @property
    def get_sender(self):
        """
        Read only getter for sender 

        Returns: transaction
        """
        return self._sender
    
    @property
    def get_receiver(self):
        """
        Read only getter for receiver 

        Returns: transaction
        """
        return self._receiver
    
    @property
    def get_amount(self):
        """
        Read only getter for amount

        Returns: transaction
        """
        return self._amount
    
    @property
    def get_timestamp(self):
        """
        Read only getter for timestamp

        Returns: transaction
        """
        return self._timestamp