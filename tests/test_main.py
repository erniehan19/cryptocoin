import pytest

import main
from ledger import Ledger


def feed_input(monkeypatch, *answers):
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(replies))


def test_short_addr_keeps_first_8_and_last_6():
    assert main.short_addr("abcdefgh-middle-uvwxyz") == "abcdefgh…uvwxyz"


@pytest.mark.parametrize("text, value", [("5", 5.0), (" 2.5 ", 2.5), ("-1", -1.0)])
def test_prompt_float_returns_the_number(monkeypatch, text, value):
    feed_input(monkeypatch, text)

    assert main.prompt_float("amount: ") == value


def test_prompt_float_asks_again_after_bad_input(monkeypatch, capsys):
    feed_input(monkeypatch, "abc", "", "7")

    assert main.prompt_float("amount: ") == 7.0
    assert capsys.readouterr().out.count("please enter a valid number") == 2


def test_empty_ledger_prints_placeholder(capsys):
    main.print_ledger(Ledger())

    assert "(empty)" in capsys.readouterr().out


@pytest.mark.xfail(strict=True, raises=AssertionError,
                   reason="main() reports success even when the transfer is rejected")
def test_rejected_transfer_is_not_reported_as_complete(monkeypatch, capsys):
    # starting balance 10, try to send 20, then quit
    feed_input(monkeypatch, "10", "20", "n")

    main.main()

    assert "transaction complete" not in capsys.readouterr().out
