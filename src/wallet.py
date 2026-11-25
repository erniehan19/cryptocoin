import secrets
import hashlib

class Wallet:
    """
    Creates a new wallet
    """
    def __init__(
            self, 
            private_key: str,
            public_key:  str,
            address:     str,
            balance:     float
        ):
        self.private_key = private_key
        self.public_key  = public_key
        self.address     = address
        self.balance     = balance 
    
    @classmethod
    def create_new_wallet(cls):
        """
        Create a new wallet
            - generate public/private key
            - generate wallet address
            - append this wallet to the wallet registry
        """
        # generate a public key + hash using SHA-256 + convert to hexadecimal
        raw_public_key = secrets.randbits(256)
        public_key = hashlib.sha256(raw_public_key.to_bytes(32)).hexdigest()
        
        # generate a private key + hash using SHA-256 + convert to hexadecimal
        raw_private_key = secrets.randbits(256) 
        private_key = hashlib.sha256(raw_private_key.to_bytes(32)).hexdigest()

        # generate an address by RIPEMD-160 hashing the public key
        address = hashlib.new('ripemd160', public_key.encode()).hexdigest()

        return cls(private_key, public_key, address, 0.0)
        