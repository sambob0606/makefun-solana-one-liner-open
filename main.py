from pathlib import Path

LINE = "One shared ledger, blink-fast settlement, sub-cent fees: Solana lets payments, tickets, and games move at internet speed."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
