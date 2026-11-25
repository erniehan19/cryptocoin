from block import Block

class Miner: 
    def __init__(self, block: Block, difficulty: int):
        self.block = block
        self.difficulty = difficulty

    def solve_hash(self):
        """
        tries different nonce values until the hash starts with N leading zeros (N = difficulty)
        """
        