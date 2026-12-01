from block import Block, calculate_merkle_root
from transaction import Transaction

class Blockchain:
    """
    A class to represent a blockchain.
    """
    def __init__(self, difficulty: int = 4):
        if isinstance(difficulty, bool) or not isinstance(difficulty, int) or difficulty < 1:
            raise ValueError("difficulty must be a positive integer")
        self.difficulty = difficulty
        self.blockchain = [self._genesis_block()] # contains genesis block in the beginning

    def _genesis_block(self) -> Block:
        genesis = Block(
            prev_hash="0",
            timestamp=0,
            bits=self.difficulty,
            nonce=0,
            transactions=[],
            block_number=0,
        )
        genesis.add_hash()
        return genesis
    
    def latest_block(self) -> Block:
        return self.blockchain[-1]

    def _check_block(self, block: Block, prev: Block) -> None:
        """
        checks one block against the block before it
        raises: ValueError describing the first rule the block breaks
        """
        # stored hash exists and matches recalculated hash
        if block.hash is None or block.hash != block.calculate_hash():
            raise ValueError("hash is missing or does not match block contents")
        # previous hash matches
        if block.prev_hash != prev.hash:
            raise ValueError("prev_hash does not match previous block")
        # block number matches
        if block.block_number != prev.block_number + 1:
            raise ValueError("wrong block number")
        # hash has leading zeros (proof of work)
        if not block.hash.startswith("0" * self.difficulty):
            raise ValueError("proof of work not satisfied")
        # reward exists and is between 0 and 50
        reward = block.transactions[0] if block.transactions else None
        if not isinstance(reward, Transaction):
            raise ValueError("first transaction must be the reward")
        if reward.get_amount < 0:
            raise ValueError("reward is negative")
        if reward.get_amount > 50:
            raise ValueError("reward exceeds 50")
        # transactions have not changed since the merkle root was calculated
        if block.merkle_root != calculate_merkle_root(block.transactions):
            raise ValueError("transactions do not match merkle root")

    def add_block(self, block: Block):
        """
        adds a block to the chain after checking it against the latest block
        raises: ValueError if the block is invalid
        """
        self._check_block(block, self.latest_block())
        self.blockchain.append(block)

    def validate_blockchain(self) -> bool: 
        """
        go through each block in the blockchain and check validity

        validity includes: 
            - Genesis prev is "0"
            - Hash matches recalculation
            - Previous hash matches
            - Block number matches
            - Hash has zeros
            - Reward between 0 and 50
            - Transactions match the merkle root
        
        TODO: the validation is way too inefficient for a long chain.
        """
        # genesis prev is "0" and its hash and transactions are intact
        genesis = self.blockchain[0]
        if genesis.prev_hash != "0":
            return False
        if genesis.hash != genesis.calculate_hash():
            return False
        if genesis.merkle_root != calculate_merkle_root(genesis.transactions):
            return False

        for i in range(1, len(self.blockchain)):
            try:
                self._check_block(self.blockchain[i], self.blockchain[i - 1])
            except ValueError:
                return False

        return True
            
            

    