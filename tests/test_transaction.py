from datetime import datetime

import pytest

from transaction import Transaction

TIMESTAMP = datetime(2026, 1, 2, 3, 4, 5)


@pytest.fixture
def txn(sender, receiver):
    return Transaction(sender, receiver, 30, TIMESTAMP)


def test_getters_return_constructor_values(txn, sender, receiver):
    assert txn.get_sender is sender
    assert txn.get_receiver is receiver
    assert txn.get_amount == 30
    assert txn.get_timestamp == TIMESTAMP


@pytest.mark.parametrize("name", ["get_sender", "get_receiver", "get_amount", "get_timestamp"])
def test_getters_are_read_only(txn, name):
    with pytest.raises(AttributeError):
        setattr(txn, name, "changed")


def test_repr_includes_amount_and_timestamp(txn):
    assert "30" in repr(txn)
    assert str(TIMESTAMP) in repr(txn)


@pytest.mark.parametrize("missing", ["sender", "receiver", "amount", "timestamp"])
def test_every_field_is_required(missing):
    fields = {"sender": "a", "receiver": "b", "amount": 1, "timestamp": TIMESTAMP}
    del fields[missing]

    with pytest.raises(TypeError):
        Transaction(**fields)


# txid

def make_txn(**overrides):
    fields = dict(sender="alice", receiver="bob", amount=5, timestamp=TIMESTAMP)
    fields.update(overrides)
    return Transaction(**fields)


def test_same_fields_give_the_same_txid():
    assert make_txn().txid == make_txn().txid
    assert len(make_txn().txid) == 64


@pytest.mark.parametrize("field, value", [
    ("sender", "carol"), ("receiver", "carol"), ("amount", 6),
    ("timestamp", datetime(2026, 1, 2, 3, 4, 6)),
])
def test_changing_a_field_changes_the_txid(field, value):
    assert make_txn(**{field: value}).txid != make_txn().txid


def test_txid_keeps_fields_separate():
    assert make_txn(amount=1, timestamp=23).txid != make_txn(amount=12, timestamp=3).txid


def test_txid_uses_wallet_addresses(txn, sender, receiver):
    same = Transaction(sender.address, receiver.address, 30, TIMESTAMP)

    assert txn.txid == same.txid


def test_txid_follows_a_changed_field():
    transaction = make_txn()
    before = transaction.txid

    transaction._amount = 500

    assert transaction.txid != before
