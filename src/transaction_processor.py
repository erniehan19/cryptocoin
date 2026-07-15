from wallet_registry import WalletRegistry
from wallet import Wallet
from ledger import Ledger

class TransactionProcessor:
    """
    Handles transactions
        - verification (receiver, sender and account balance)
    """
    def __init__(self, 
                 sender:   Wallet, 
                 receiver: Wallet, 
                 amount:   float, 
                 registry: WalletRegistry,
                 ledger: Ledger,
                 ):
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.registry = registry
        self.ledger = ledger
    
    def _check_enough_balance(self) -> bool:
        """
        Checks if there's enough balance to send the amount
        """
        if self.sender.balance >= self.amount:
            return True
        return False

    def _check_if_sender_exists(self) -> bool:
        """
        Checks if sender exists by checking the wallet registry
        """
        sender_exist = self.registry.wallet_lookup(self.sender.address)
        if sender_exist:
            return True
        return False

    def _check_if_receiver_exists(self) -> bool:
        """
        Checks if receiver exists by checking the wallet registry
        """
        receiver_exist = self.registry.wallet_lookup(self.receiver.address)
        if receiver_exist:
            return True
        return False

    def _check_negative_amount(self) -> bool:
        if self.amount < 0:
            return True
        return False

    def _update_sender_balance(self):
        """
        Updates the sender balance if enough balance (subtracts "amount" from the sender balance)
        """
        if self._check_enough_balance():
            self.sender.balance -= self.amount
    
    def _update_receiver_balance(self):
        """
        Updates the receiver balance (adds the "amount" to the receiver)
        """
        self.receiver.balance += self.amount
                
    def _add_transaction_to_ledger(self):
        """
        Adds transaction to the ledger and displays the entire ledger. 
        """
        transaction = (self.sender.address, self.receiver.address, self.amount)
        
        self.ledger.add_transaction_to_ledger(transaction)

        print("\n")
        print(self.ledger.return_ledger())

    def transaction(self):
        # pre-checks:
        if not self._check_if_receiver_exists() or not self._check_if_sender_exists():
            print("Transaction cannot be made! Check if the receiver exists")
            return
        if self._check_negative_amount():
            print("Cannot send a negative amount")
            return
        if not self._check_enough_balance():
            print("Not enough balance!")
            return

        # update sender/receiver balance
        self._update_sender_balance()
        self._update_receiver_balance()

        # add the transaction to the ledger
        self._add_transaction_to_ledger()