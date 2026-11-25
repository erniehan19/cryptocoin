import hashlib

class Block: 
    def __init__(self, timestamp, nonce, merkle_root, prev_hash, transactions, block_number):
        self.timestamp = timestamp
        self.nonce = nonce
        self.merkle_root = merkle_root
        self.prev_hash = prev_hash
        self.transactions = transactions # the first element in the transactions array is reward
        self.block_number = block_number
        self.hash = None

    def calculate_hash(self) -> str:
        """
        calculates the hash of a single block by using its metadata (timestamp, nonce, merkle root, previous hash, transactions, block number) and encoding it using SHA256
        returns: hash of the block as a hexadecimal string
        """
        # turn every field into a string 
        timestamp_str = str(self.timestamp)
        nonce_str = str(self.nonce)
        merkle_root_str = str(self.merkle_root)
        prev_hash_str = str(self.prev_hash)
        transactions_str = str(self.transactions)
        block_number_str = str(self.block_number)

        # join all the fields together to a single string
        block_data = timestamp_str + nonce_str + merkle_root_str + prev_hash_str + transactions_str + block_number_str

        # string -> bytes
        block_data_bytes = block_data.encode('utf-8')

        # encode the bytes using SHA256 and convert to hexadecimal string
        block_hash = hashlib.sha256(block_data_bytes).hexdigest()

        return block_hash

    def add_hash(self) -> None: 
        """
        adds the calcualted hash to the block
        """
        self.hash = self.calculate_hash()

