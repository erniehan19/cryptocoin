import hashlib

import pytest

from block import Block, calculate_merkle_root
from transaction import Transaction

EMPTY_ROOT = hashlib.sha256(b"").hexdigest()


def make_block(**overrides):
    fields = dict(prev_hash="abc", timestamp=1, bits=2,
                  nonce=3, transactions=[], block_number=1)
    fields.update(overrides)
    return Block(**fields)


def txn(amount):
    return Transaction("alice", "bob", amount, 0)


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def test_hash_is_sha256_of_the_header():
    assert make_block().calculate_hash() == sha("abc" + EMPTY_ROOT + "123")


def test_same_header_gives_same_hash():
    assert make_block().calculate_hash() == make_block().calculate_hash()


@pytest.mark.parametrize("field, value", [
    ("prev_hash", "abd"), ("merkle_root", "other"), ("timestamp", 9),
    ("bits", 9), ("nonce", 9),
])
def test_changing_a_header_field_changes_the_hash(field, value):
    block = make_block()

    setattr(block, field, value)

    assert block.calculate_hash() != make_block().calculate_hash()


def test_add_hash_stores_the_calculated_hash():
    block = make_block()
    assert block.hash is None

    block.add_hash()

    assert block.hash == block.calculate_hash()


def test_empty_header_values_still_hash():
    block = make_block(prev_hash="", timestamp=0, bits=0, nonce=0)

    assert len(block.calculate_hash()) == 64


def test_changing_transactions_changes_the_hash():
    assert make_block(transactions=[txn(1)]).calculate_hash() != make_block(transactions=[txn(2)]).calculate_hash()


def test_block_calculates_its_merkle_root():
    transactions = [txn(1), txn(2)]

    assert make_block(transactions=transactions).merkle_root == calculate_merkle_root(transactions)


# merkle root

def test_merkle_root_of_no_transactions():
    assert calculate_merkle_root([]) == EMPTY_ROOT


def test_merkle_root_of_one_transaction_is_its_txid():
    assert calculate_merkle_root([txn(1)]) == txn(1).txid


def test_merkle_root_of_two_and_four_transactions():
    a, b, c, d = (txn(n).txid for n in range(1, 5))

    assert calculate_merkle_root([txn(1), txn(2)]) == sha(a + b)
    assert calculate_merkle_root([txn(n) for n in range(1, 5)]) == sha(sha(a + b) + sha(c + d))


def test_merkle_root_carries_the_odd_hash_up():
    a, b, c, d, e = (txn(n).txid for n in range(1, 6))

    assert calculate_merkle_root([txn(1), txn(2), txn(3)]) == sha(sha(a + b) + c)
    assert calculate_merkle_root([txn(n) for n in range(1, 6)]) == sha(sha(sha(a + b) + sha(c + d)) + e)


def test_repeating_the_last_transaction_changes_the_merkle_root():
    three = [txn(1), txn(2), txn(3)]

    assert calculate_merkle_root(three) != calculate_merkle_root(three + [txn(3)])


def test_transaction_order_changes_the_merkle_root():
    assert calculate_merkle_root([txn(1), txn(2)]) != calculate_merkle_root([txn(2), txn(1)])
