import pytest

from wallet import Wallet
from wallet_registry import WalletRegistry


def test_lookup_is_false_before_adding_and_true_after():
    registry = WalletRegistry()
    wallet = Wallet.create_new_wallet()

    assert registry.wallet_lookup(wallet.address) is False
    registry.add_new_wallet(wallet)
    assert registry.wallet_lookup(wallet.address) is True


def test_return_user_returns_the_added_wallet(registry, sender, receiver):
    assert registry.return_user(sender.address) is sender
    assert registry.return_user(receiver.address) is receiver


@pytest.mark.parametrize("address", ["unknown", "", None])
def test_unknown_address(address):
    registry = WalletRegistry()

    assert registry.wallet_lookup(address) is False
    with pytest.raises(KeyError):
        registry.return_user(address)


def test_adding_none_raises():
    with pytest.raises(AttributeError):
        WalletRegistry().add_new_wallet(None)


@pytest.mark.xfail(strict=True, raises=pytest.fail.Exception,
                   reason="add_new_wallet silently overwrites a duplicate address")
def test_duplicate_address_is_rejected_and_original_kept(registry, sender):
    impostor = Wallet("other-private", "other-public", sender.address, 0.0)

    with pytest.raises(ValueError):
        registry.add_new_wallet(impostor)

    assert registry.return_user(sender.address) is sender
