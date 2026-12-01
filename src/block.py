import hashlib

def calculate_merkle_root(transactions) -> str:
    """
    hashes the txids two at a time until the root (merkle root)
    a pairless node is carried up unchanged
    returns: root as a hexadecimal string (hash of an empty string if there are no transactions)
    """
    hashes = [t.txid for t in transactions] or [hashlib.sha256(b"").hexdigest()]

    while len(hashes) > 1:
        paired = [hashlib.sha256((left + right).encode('utf-8')).hexdigest()
                  for left, right in zip(hashes[::2], hashes[1::2])]
        if len(hashes) % 2:
            paired.append(hashes[-1])
        hashes = paired

    return hashes[0]

class Block: 
    def __init__(self, prev_hash, timestamp, bits, nonce, transactions, block_number):
        # header fields, in hashing order
        self.prev_hash = prev_hash
        self.merkle_root = calculate_merkle_root(transactions)
        self.timestamp = timestamp
        self.bits = bits # difficulty
        self.nonce = nonce
        self.transactions = transactions # the first element in the transactions array is reward
        self.block_number = block_number
        self.hash = None

    def calculate_hash(self) -> str:
        """
        calculates the hash of a single block by using its header (previous hash, merkle root, timestamp, bits, nonce) and encoding it using SHA256
        returns: hash of the block as a hexadecimal string
        """
        # turn every header field into a string
        prev_hash_str = str(self.prev_hash)
        merkle_root_str = str(self.merkle_root)
        timestamp_str = str(self.timestamp)
        bits_str = str(self.bits)
        nonce_str = str(self.nonce)

        # join all the header fields together to a single string
        block_data = prev_hash_str + merkle_root_str + timestamp_str + bits_str + nonce_str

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

