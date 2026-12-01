import pytest

from block import Block
from blockchain import Blockchain
from transaction import Transaction

DIFFICULTY = 1


def reward(amount=50):
    return Transaction("network", "miner", amount, 0)


def mine(block):
    while not block.calculate_hash().startswith("0" * DIFFICULTY):
        block.nonce += 1
    block.add_hash()
    return block


def make_block(chain, **overrides):
    """a block that is valid apart from the overrides, then mined"""
    prev = chain.latest_block()
    fields = dict(prev_hash=prev.hash, timestamp=1, bits=DIFFICULTY,
                  nonce=0, transactions=[reward()], block_number=prev.block_number + 1)
    fields.update(overrides)
    return mine(Block(**fields))


@pytest.fixture
def chain():
    return Blockchain(difficulty=DIFFICULTY)


def assert_rejected(chain, block, message):
    length = len(chain.blockchain)
    with pytest.raises(ValueError, match=message):
        chain.add_block(block)
    assert len(chain.blockchain) == length


# construction

def test_new_chain_holds_a_valid_genesis_block(chain):
    [genesis] = chain.blockchain

    assert (genesis.prev_hash, genesis.block_number) == ("0", 0)
    assert genesis.hash == genesis.calculate_hash()
    assert chain.validate_blockchain() is True


def test_default_difficulty_is_four():
    assert Blockchain().difficulty == 4


@pytest.mark.parametrize("difficulty", [0, -1, 1.5, "4", None])
def test_bad_difficulty_is_rejected(difficulty):
    with pytest.raises(ValueError):
        Blockchain(difficulty=difficulty)


def test_boolean_difficulty_is_rejected():
    with pytest.raises(ValueError):
        Blockchain(difficulty=True)


# adding blocks

def test_valid_blocks_are_added_in_order(chain):
    first = make_block(chain)
    chain.add_block(first)
    second = make_block(chain)
    chain.add_block(second)

    assert chain.blockchain[1:] == [first, second]
    assert chain.latest_block() is second
    assert chain.validate_blockchain() is True


@pytest.mark.parametrize("amount", [0, 50])
def test_boundary_rewards_are_accepted(chain, amount):
    chain.add_block(make_block(chain, transactions=[reward(amount)]))

    assert len(chain.blockchain) == 2


def test_missing_hash_is_rejected(chain):
    block = make_block(chain)
    block.hash = None

    assert_rejected(chain, block, "hash is missing")


def test_wrong_hash_is_rejected(chain):
    block = make_block(chain)
    block.hash = "0" * 64

    assert_rejected(chain, block, "does not match block contents")


def test_wrong_prev_hash_is_rejected(chain):
    assert_rejected(chain, make_block(chain, prev_hash="wrong"), "prev_hash")


@pytest.mark.parametrize("number", [0, 2, -1])
def test_wrong_block_number_is_rejected(chain, number):
    assert_rejected(chain, make_block(chain, block_number=number), "block number")


def test_insufficient_proof_of_work_is_rejected(chain):
    block = make_block(chain)
    while block.calculate_hash().startswith("0"):
        block.nonce += 1
    block.add_hash()

    assert_rejected(chain, block, "proof of work")


@pytest.mark.parametrize("transactions", [[], None, ["not a transaction"]])
def test_missing_reward_is_rejected(chain, transactions):
    block = make_block(chain)
    block.transactions = transactions

    assert_rejected(chain, block, "must be the reward")


@pytest.mark.parametrize("amount", [50.01, 51])
def test_reward_over_50_is_rejected(chain, amount):
    assert_rejected(chain, make_block(chain, transactions=[reward(amount)]), "exceeds 50")


def test_adding_none_raises(chain):
    with pytest.raises(AttributeError):
        chain.add_block(None)


@pytest.mark.parametrize("amount", [-0.01, -1])
def test_negative_reward_is_rejected(chain, amount):
    assert_rejected(chain, make_block(chain, transactions=[reward(amount)]), "reward is negative")


# tampering

@pytest.mark.parametrize("index, field, value", [
    (0, "prev_hash", "1"),
    (0, "nonce", 999),
    (1, "timestamp", 999),
    (1, "hash", "0" * 64),
])
def test_tampering_with_a_block_fails_validation(chain, index, field, value):
    chain.add_block(make_block(chain))
    chain.add_block(make_block(chain))

    setattr(chain.blockchain[index], field, value)

    assert chain.validate_blockchain() is False


def test_remined_old_block_breaks_the_link_to_the_next(chain):
    chain.add_block(make_block(chain))
    chain.add_block(make_block(chain))
    old = chain.blockchain[1]
    old.timestamp = 999
    mine(old)

    assert chain.validate_blockchain() is False


def test_tampering_with_a_transaction_fails_validation(chain):
    payment = Transaction("alice", "bob", 5, 0)
    chain.add_block(make_block(chain, transactions=[reward(), payment]))

    chain.blockchain[1].transactions[1] = Transaction("alice", "mallory", 500, 0)

    assert chain.validate_blockchain() is False


@pytest.mark.parametrize("change", [
    lambda txns: txns.append(Transaction("alice", "mallory", 500, 0)),
    lambda txns: txns.pop(),
    lambda txns: setattr(txns[1], "_amount", 500),
])
def test_transactions_changed_after_mining_are_rejected(chain, change):
    block = make_block(chain, transactions=[reward(), Transaction("alice", "bob", 5, 0)])

    change(block.transactions)

    assert_rejected(chain, block, "merkle root")


def test_adding_a_transaction_to_genesis_fails_validation(chain):
    chain.blockchain[0].transactions.append(reward())

    assert chain.validate_blockchain() is False
