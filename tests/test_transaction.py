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
