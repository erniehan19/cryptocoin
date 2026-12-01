from wallet_registry import WalletRegistry
from wallet import Wallet
from ledger import Ledger
from transaction import Transaction
from datetime import datetime 

class TransactionProcessor:
    """
    Handles transactions
        - verification (receiver, sender and account balance)
        - creates a transaction + updates the ledger
    """
    def __init__(self, 
                 registry: WalletRegistry,
                 ledger: Ledger,
                 ):
        self.registry = registry
        self.ledger = ledger
    
    def _check_enough_balance(self, transaction: Transaction) -> bool:
        """
        Checks if there's enough balance to send the amount
        """
        sender = transaction.get_sender
        amount = transaction.get_amount

        if amount <= sender.balance:
            return True
        return False

    def _check_if_sender_exists(self, transaction: Transaction) -> bool:
        """
        Checks if sender exists by checking the wallet registry
        """
        sender = transaction.get_sender

        sender_exist = self.registry.wallet_lookup(sender.address)
        if sender_exist:
            return True
        return False

    def _check_if_receiver_exists(self, transaction: Transaction) -> bool:
        """
        Checks if receiver exists by checking the wallet registry
        """
        receiver = transaction.get_receiver

        receiver_exist = self.registry.wallet_lookup(receiver.address)
        if receiver_exist:
            return True
        return False

    def _check_positive_amount(self, transaction: Transaction) -> bool:
        if transaction.get_amount > 0:
            return True
        return False

    def _update_sender_balance(self, transaction: Transaction):
        """
        Updates the sender balance if enough balance (subtracts "amount" from the sender balance)
        """
        sender = transaction.get_sender

        if self._check_enough_balance(transaction):
            sender.balance -= transaction.get_amount
    
    def _update_receiver_balance(self, transaction: Transaction):
        """
        Updates the receiver balance (adds the "amount" to the receiver)
        """
        receiver = transaction.get_receiver

        receiver.balance += transaction.get_amount
                
    def _add_transaction_to_ledger(self, transaction: Transaction):
        """
        Adds the transaction to the ledger.
        """
        self.ledger.add_transaction_to_ledger(transaction)

    def transaction(self, sender: Wallet, receiver: Wallet, amount: int) -> bool:
        """
        Transacation validation + update sender/receiver balance + add transaction to ledger

        Returns True if the transaction was made, False if it was rejected
        """
        timestamp = datetime.now()
        
        # instantiate transaction object
        transaction = Transaction(sender, receiver, amount, timestamp)
        
        # pre-checks:
        if not self._check_if_receiver_exists(transaction) or not self._check_if_sender_exists(transaction):
            print("Transaction cannot be made! Check if the receiver exists")
            return False
        if not self._check_positive_amount(transaction):
            print("Cannot send a negative amount")
            return False
        if not self._check_enough_balance(transaction):
            print("Not enough balance!")
            return False

        # update sender/receiver balance
        self._update_sender_balance(transaction)
        self._update_receiver_balance(transaction)

        # add the transaction to the ledger
        self._add_transaction_to_ledger(transaction)
        return True