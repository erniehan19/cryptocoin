import pytest

from block import Block
from blockchain import Blockchain
from miner import Miner
from transaction import Transaction


def make_block(prev_hash="0"):
    return Block(prev_hash=prev_hash, merkle_root="root", timestamp=1, bits=2, nonce=0,
                 transactions=[Transaction("network", "miner", 50, 0)], block_number=1)


@pytest.mark.parametrize("difficulty", [0, 1, 2])
def test_solve_hash_meets_the_difficulty(difficulty):
    block = make_block()

    Miner(block, difficulty).solve_hash()

    assert block.hash.startswith("0" * difficulty)
    assert block.hash == block.calculate_hash()


def test_mined_block_is_accepted_by_the_chain():
    chain = Blockchain(difficulty=2)
    block = make_block(prev_hash=chain.latest_block().hash)

    Miner(block, chain.difficulty).solve_hash()
    chain.add_block(block)

    assert chain.latest_block() is block


@pytest.mark.parametrize("difficulty", [0, 64])
def test_boundary_difficulty_is_allowed(difficulty):
    # construction only: difficulty 64 would never finish mining
    assert Miner(make_block(), difficulty).difficulty == difficulty


@pytest.mark.parametrize("difficulty", [-1, 65])
def test_out_of_range_difficulty_is_rejected(difficulty):
    with pytest.raises(ValueError):
        Miner(make_block(), difficulty)


@pytest.mark.parametrize("difficulty", ["4", None])
def test_non_numeric_difficulty_is_rejected(difficulty):
    with pytest.raises(TypeError):
        Miner(make_block(), difficulty)


# solve_hash is not called here: with 1.5 the workers crash and it waits forever
@pytest.mark.xfail(strict=True, raises=pytest.fail.Exception,
                   reason="a non-integer difficulty passes the range check")
def test_non_integer_difficulty_is_rejected():
    with pytest.raises((TypeError, ValueError)):
        Miner(make_block(), 1.5)
