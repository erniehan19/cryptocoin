from collections import defaultdict
from wallet import Wallet

class WalletRegistry:
    def __init__(self):
        self.wallet_registry = {}

    def add_new_wallet(self, new_wallet: Wallet) -> None:
        """
        Add a new wallet to the wallet registry
        raises: ValueError if the address is already registered
        """
        if new_wallet.address in self.wallet_registry:
            raise ValueError("address is already registered")
        self.wallet_registry[new_wallet.address] = new_wallet
    
    def wallet_lookup(self, address: str) -> bool:
        """
        Lookup a wallet from the wallet registry using its address
        
        Return True if the wallet exist, False otherwise. 
        """
        if self.wallet_registry.get(address):
            return True
        return False

    def return_user(self, address: str) -> Wallet | None:
        if self.wallet_registry.get(address):
            return self.wallet_registry[address]
        else:
            raise KeyError("User doesn't exist!")