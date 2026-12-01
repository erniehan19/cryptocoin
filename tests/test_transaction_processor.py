from datetime import datetime

import pytest

from ledger import Ledger
from transaction_processor import TransactionProcessor
from wallet import Wallet


@pytest.fixture
def ledger():
    return Ledger()


@pytest.fixture
def processor(registry, ledger):
    return TransactionProcessor(registry=registry, ledger=ledger)


def assert_nothing_changed(sender, receiver, ledger):
    assert sender.balance == 100.0
    assert receiver.balance == 0.0
    assert ledger.return_ledger() == []


# happy path

def test_valid_send_updates_balances_and_ledger(processor, sender, receiver, ledger):
    before = datetime.now()
    result = processor.transaction(sender, receiver, 30)
    after = datetime.now()

    assert result is True

    assert sender.balance == 70.0
    assert receiver.balance == 30.0
    [entry] = ledger.return_ledger()
    assert entry.get_sender is sender
    assert entry.get_receiver is receiver
    assert entry.get_amount == 30
    assert before <= entry.get_timestamp <= after


def test_several_sends_accumulate(processor, sender, receiver, ledger):
    processor.transaction(sender, receiver, 30)
    processor.transaction(sender, receiver, 20)

    assert (sender.balance, receiver.balance) == (50.0, 50.0)
    assert [t.get_amount for t in ledger.return_ledger()] == [30, 20]


# edge cases

@pytest.mark.parametrize("amount", [100, 0.01])
def test_boundary_amounts_are_accepted(processor, sender, receiver, ledger, amount):
    processor.transaction(sender, receiver, amount)

    assert sender.balance == pytest.approx(100 - amount)
    assert receiver.balance == pytest.approx(amount)
    assert len(ledger.return_ledger()) == 1


def test_sending_to_self_keeps_balance(processor, sender, ledger):
    processor.transaction(sender, sender, 30)

    assert sender.balance == 100.0
    assert len(ledger.return_ledger()) == 1


# rejected transactions

@pytest.mark.parametrize("amount, message", [
    (0, "negative amount"),
    (-1, "negative amount"),
    (float("nan"), "negative amount"),
    (100.01, "Not enough balance"),
    (float("inf"), "Not enough balance"),
])
def test_bad_amount_is_rejected(processor, sender, receiver, ledger, capsys, amount, message):
    assert processor.transaction(sender, receiver, amount) is False

    assert message in capsys.readouterr().out
    assert_nothing_changed(sender, receiver, ledger)


@pytest.mark.parametrize("amount", [None, "30", ""])
def test_non_numeric_amount_raises_and_changes_nothing(processor, sender, receiver, ledger, amount):
    with pytest.raises(TypeError):
        processor.transaction(sender, receiver, amount)

    assert_nothing_changed(sender, receiver, ledger)


@pytest.mark.parametrize("role", ["sender", "receiver"])
def test_unregistered_wallet_is_rejected(processor, sender, receiver, ledger, role):
    stranger = Wallet.create_new_wallet()
    stranger.balance = 100.0
    parties = {"sender": sender, "receiver": receiver, role: stranger}

    assert processor.transaction(parties["sender"], parties["receiver"], 30) is False

    assert stranger.balance == 100.0
    assert_nothing_changed(sender, receiver, ledger)


@pytest.mark.parametrize("role", ["sender", "receiver"])
@pytest.mark.parametrize("bad_value", [None, "", "not-a-wallet"])
def test_missing_or_wrong_type_party_changes_nothing(processor, sender, receiver, ledger, role, bad_value):
    parties = {"sender": sender, "receiver": receiver, role: bad_value}

    # today this surfaces as AttributeError; see the xfail test below
    with pytest.raises(AttributeError):
        processor.transaction(parties["sender"], parties["receiver"], 30)

    assert_nothing_changed(sender, receiver, ledger)


@pytest.mark.xfail(strict=True, raises=AssertionError,
                   reason="only the address is checked, not that it is the registered wallet")
def test_impostor_with_a_registered_address_is_rejected(processor, sender, receiver, ledger):
    impostor = Wallet("fake-private", "fake-public", sender.address, 1_000_000.0)

    processor.transaction(impostor, receiver, 500)

    assert receiver.balance == 0.0
    assert ledger.return_ledger() == []
