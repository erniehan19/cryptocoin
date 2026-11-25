ROADMAP

WHAT THIS PROJECT IS

A small cryptocurrency built from scratch in Python.

How it works, in plain words:

1. A user makes a wallet. The wallet is saved in the wallet registry.
2. The user sends coins. The transaction processor checks the transaction is OK and puts it in a waiting list.
3. When 3 transactions are waiting, they are bundled into a block.
4. A miner does a puzzle (proof of work) to "seal" the block. The miner who solves it gets 50 coins as a reward.
5. The sealed block is added to the blockchain. Balances update only now.

WHAT EXISTS TODAY

- Wallet, wallet registry, transaction, transaction processor, ledger, and a demo in main.py.
- What's missing: blocks, a blockchain, mining, rewards, and signatures.

WHAT TO DO NEXT

Do these in order. Each step says what to build and how to know it works.

Step 1: Block and Blockchain

- Build: a Block (holds some transactions, plus the hash of the block before it) and a Blockchain (a list of blocks).
- Works when: if you change anything in an old block, a check function says "chain is broken".

my take:

Step 2: Miner

- Build: a miner that keeps trying numbers until the block's hash starts with enough zeros (a puzzle).
- Works when: a mined block passes the check, and a block with a made-up number is rejected.

Step 3: Balances and the reward

- Build: move balances out of Wallet into one place that updates only when a block is added. Add the reward: the first transaction in every block gives 50 coins to the miner.
- Works when: balances don't change until a block is added, and a block that gives the miner more than 50 is rejected.

Step 4: Signatures

- Build: each transaction is signed with the sender's private key, and checked with their public key. Use a real keypair library.
- Works when: a transaction with a wrong signature is rejected.

Step 5: Waiting list and putting it together

- Build: a waiting list for valid transactions. When 3 are waiting, make a block, mine it, and add it to the chain. Update main.py to show blocks instead of the old ledger.
- Works when: you can run main.py, send 3 transactions, and see a mined block appear.

SETTINGS I PICKED (change them if you want)

- 3 transactions per block
- Puzzle difficulty is fixed (takes under a second)
- Reward is 50 coins per block
- One wallet does all the mining
- Everything runs in one program, no network

LATER (not now)

- Make the puzzle harder or easier automatically
- Transaction fees for the miner
- Seed phrase for wallets
- Several computers running the network
- Save the chain to a file

PARKED

- Handling errors and crashes carefully. We decided to skip this until the 5 steps above are done.
