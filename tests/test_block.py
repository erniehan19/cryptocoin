import hashlib

import pytest

from block import Block


def make_block(**overrides):
    fields = dict(prev_hash="abc", merkle_root="root", timestamp=1, bits=2,
                  nonce=3, transactions=[], block_number=1)
    fields.update(overrides)
    return Block(**fields)


def test_hash_is_sha256_of_the_header():
    assert make_block().calculate_hash() == hashlib.sha256(b"abcroot123").hexdigest()


def test_same_header_gives_same_hash():
    assert make_block().calculate_hash() == make_block().calculate_hash()


@pytest.mark.parametrize("field, value", [
    ("prev_hash", "abd"), ("merkle_root", "other"), ("timestamp", 9),
    ("bits", 9), ("nonce", 9),
])
def test_changing_a_header_field_changes_the_hash(field, value):
    assert make_block(**{field: value}).calculate_hash() != make_block().calculate_hash()


def test_add_hash_stores_the_calculated_hash():
    block = make_block()
    assert block.hash is None

    block.add_hash()

    assert block.hash == block.calculate_hash()


def test_empty_header_values_still_hash():
    block = make_block(prev_hash="", merkle_root="", timestamp=0, bits=0, nonce=0)

    assert len(block.calculate_hash()) == 64


@pytest.mark.xfail(strict=True, raises=AssertionError,
                   reason="merkle_root is not computed from transactions")
def test_changing_transactions_changes_the_hash():
    assert make_block(transactions=["a"]).calculate_hash() != make_block(transactions=["b"]).calculate_hash()
