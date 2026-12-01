from block import Block
from multiprocessing import Process, Event, Queue, cpu_count

def _worker(block, difficulty, start, step, stop_event, results):
    """
    Tries different nonce values until the hash starts with N leading zeros (N = difficulty)
    Uses multiprocessing for faster computation (~5x better)
    """
    target = "0" * difficulty
    block.nonce = start
    
    # continue new nonce if hash hasn't been found
    while not stop_event.is_set():
        # check shared flag every 1000 loops
        for _ in range(1000):
            if block.calculate_hash().startswith(target): # if hash found
                results.put(block.nonce) # put the nonce in a shared queue
                stop_event.set() # notify other workers
                return
            block.nonce += step

class Miner: 
    def __init__(self, block: Block, difficulty: int):
        # a SHA256 hex digest has max 64 characters
        if not isinstance(difficulty, int) or not 0 <= difficulty <= 64:
            raise ValueError("difficulty must be an integer between 0 and 64")
        self.block = block
        self.difficulty = difficulty

    # TODO: check efficiency between multiprocessing VS brute-force
    def solve_hash(self):
        num_workers = cpu_count()
        stop_event = Event()
        results = Queue()

        # creating cpu_count() many workers
        workers = [
            Process(target=_worker, 
                    daemon=True,
                    args=(self.block, self.difficulty, i, num_workers, stop_event, results)) 
                    for i in range(num_workers)
                ]
        for w in workers: 
            w.start()

        try:
            nonce = results.get()
        finally:
            # runs on success and on interrupt (e.g. Ctrl+C), so workers always stop
            stop_event.set()
            for w in workers:
                w.join() # waits for all workers to finish

        self.block.nonce = nonce
        self.block.add_hash()