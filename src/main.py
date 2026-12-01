from wallet import Wallet
from wallet_registry import WalletRegistry
from ledger import Ledger
from transaction_processor import TransactionProcessor


class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    CYAN = "\033[36m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    RED = "\033[31m"
    MAGENTA = "\033[35m"


def banner(text: str):
    width = len(text) + 4
    print(f"\n{C.CYAN}{C.BOLD}╔{'═' * width}╗{C.RESET}")
    print(f"{C.CYAN}{C.BOLD}║  {text}  ║{C.RESET}")
    print(f"{C.CYAN}{C.BOLD}╚{'═' * width}╝{C.RESET}\n")


def short_addr(address: str) -> str:
    return f"{address[:8]}…{address[-6:]}"


def wallet_card(label: str, wallet: Wallet, color: str):
    print(f"{color}{C.BOLD}┌─ {label} {'─' * max(1, 30 - len(label))}{C.RESET}")
    print(f"{color}│{C.RESET} address  {C.DIM}{short_addr(wallet.address)}{C.RESET}")
    print(f"{color}│{C.RESET} balance  {C.BOLD}{wallet.balance:,.2f}{C.RESET}")
    print(f"{color}└{'─' * 33}{C.RESET}")


def prompt_float(prompt: str) -> float:
    while True:
        try:
            return float(input(f"{C.YELLOW}?{C.RESET} {prompt}"))
        except ValueError:
            print(f"{C.RED}  please enter a valid number{C.RESET}")


def print_ledger(ledger: Ledger):
    entries = ledger.return_ledger()
    print(f"{C.MAGENTA}{C.BOLD}┌─ ledger {'─' * 24}{C.RESET}")
    if not entries:
        print(f"{C.MAGENTA}│{C.RESET} {C.DIM}(empty){C.RESET}")
    for i, txn in enumerate(entries, start=1):
        print(
            f"{C.MAGENTA}│{C.RESET} {i}. {short_addr(txn.get_sender.address)} "
            f"{C.CYAN}→{C.RESET} {short_addr(txn.get_receiver.address)}  "
            f"{C.GREEN}{txn.get_amount:,.2f}{C.RESET}"
        )
    print(f"{C.MAGENTA}└{'─' * 33}{C.RESET}")


def main():
    registry = WalletRegistry()
    ledger = Ledger()

    sender = Wallet.create_new_wallet()
    receiver = Wallet.create_new_wallet()

    registry.add_new_wallet(sender)
    registry.add_new_wallet(receiver)

    banner("cryptocoin — transaction demo")

    starting_balance = prompt_float("starting balance for sender: ")
    sender.balance = starting_balance
    print()

    wallet_card("sender", sender, C.GREEN)
    wallet_card("receiver", receiver, C.CYAN)

    while True:
        print()
        amount = prompt_float("amount to send: ")
        print()

        processor = TransactionProcessor(
            registry=registry,
            ledger=ledger,
        )
        if processor.transaction(sender, receiver, amount):
            print(f"{C.GREEN}{C.BOLD}✓ transaction complete{C.RESET}\n")
        wallet_card("sender", sender, C.GREEN)
        wallet_card("receiver", receiver, C.CYAN)
        print()
        print_ledger(ledger)

        again = input(f"\n{C.YELLOW}?{C.RESET} send another transaction? [Y/n] ").strip().lower()
        if again in ("n", "no", "q", "quit"):
            print(f"\n{C.DIM}goodbye{C.RESET}\n")
            break


if __name__ == "__main__":
    main()
