import hashlib
import string

from wallet import Wallet


def is_hex(value, length):
    return len(value) == length and set(value) <= set(string.hexdigits)


def test_new_wallet_has_zero_balance():
    assert Wallet.create_new_wallet().balance == 0.0


def test_keys_and_address_are_hex_strings():
    wallet = Wallet.create_new_wallet()

    assert is_hex(wallet.public_key, 64)
    assert is_hex(wallet.private_key, 64)
    assert is_hex(wallet.address, 40)


def test_address_is_ripemd160_of_public_key():
    wallet = Wallet.create_new_wallet()

    expected = hashlib.new("ripemd160", wallet.public_key.encode()).hexdigest()

    assert wallet.address == expected


def test_many_wallets_have_no_duplicate_keys_or_addresses():
    count = 1000
    wallets = [Wallet.create_new_wallet() for _ in range(count)]

    keys = [w.public_key for w in wallets] + [w.private_key for w in wallets]

    assert len(set(keys)) == 2 * count
    assert len({w.address for w in wallets}) == count


def test_constructor_stores_given_values():
    wallet = Wallet("private", "public", "address", 12.5)

    assert (wallet.private_key, wallet.public_key, wallet.address, wallet.balance) == (
        "private", "public", "address", 12.5)
