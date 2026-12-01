import hashlib

class Transaction:
    def __init__(self, sender, receiver, amount, timestamp):
        self._sender = sender
        self._receiver = receiver
        self._amount = amount
        self._timestamp = timestamp

    def __repr__(self):
        return f"Transaction({self._sender}, {self._receiver}, {self._amount}, {self._timestamp})"

    @property
    def txid(self) -> str:
        """
        SHA256 of sender, receiver, amount and timestamp

        Recalculated on every access, so a changed field changes the txid
        """
        # wallets are identified by their address; plain strings are used as they are
        sender = getattr(self._sender, "address", self._sender)
        receiver = getattr(self._receiver, "address", self._receiver)
        data = repr((sender, receiver, self._amount, str(self._timestamp)))
        return hashlib.sha256(data.encode('utf-8')).hexdigest()

    @property
    def get_sender(self):
        """
        Read only getter for sender 

        Returns: sender
        """
        return self._sender
    
    @property
    def get_receiver(self):
        """
        Read only getter for receiver 

        Returns: receiver
        """
        return self._receiver
    
    @property
    def get_amount(self):
        """
        Read only getter for amount

        Returns: amount
        """
        return self._amount
    
    @property
    def get_timestamp(self):
        """
        Read only getter for timestamp

        Returns: timestamp
        """
        return self._timestamp