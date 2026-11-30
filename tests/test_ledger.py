import pytest

from ledger import Ledger


def test_new_ledger_is_empty():
    assert Ledger().return_ledger() == []


def test_transactions_are_kept_in_order():
    ledger = Ledger()

    ledger.add_transaction_to_ledger("first")
    ledger.add_transaction_to_ledger("second")

    assert ledger.return_ledger() == ["first", "second"]


def test_ledgers_do_not_share_entries():
    first, second = Ledger(), Ledger()

    first.add_transaction_to_ledger("only in first")

    assert second.return_ledger() == []


@pytest.mark.xfail(strict=True, raises=AssertionError,
                   reason="return_ledger exposes the internal list")
def test_changing_the_returned_list_does_not_change_the_ledger():
    ledger = Ledger()
    ledger.add_transaction_to_ledger("kept")

    ledger.return_ledger().clear()

    assert ledger.return_ledger() == ["kept"]
