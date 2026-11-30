import pytest

from wallet import Wallet
from wallet_registry import WalletRegistry


@pytest.fixture
def sender():
    wallet = Wallet.create_new_wallet()
    wallet.balance = 100.0
    return wallet


@pytest.fixture
def receiver():
    return Wallet.create_new_wallet()


@pytest.fixture
def registry(sender, receiver):
    registry = WalletRegistry()
    registry.add_new_wallet(sender)
    registry.add_new_wallet(receiver)
    return registry
