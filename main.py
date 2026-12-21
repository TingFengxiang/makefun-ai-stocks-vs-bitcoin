"""AI Stocks or Bitcoin: One Line, One Year Out: judged line.

The call is AI stocks over Bitcoin for the next year, argued in one
breath: earnings compound on their own, while Bitcoin's price mostly
waits for a bigger believer to arrive. The contrast between cash
flow and pure conviction is the whole thesis in miniature.
"""

import os

CALL = (
    "AI stocks beat Bitcoin over the next year: earnings compound, "
    "while BTC mostly waits for a bigger believer to arrive."
)
TARGET = "/output/entry.txt"


def emit() -> None:
    """Create the output folder if needed and store the call there."""
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    emit()
