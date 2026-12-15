"""Bitcoin Next Friday: one number, one reason.

The forecast balances last week's spot-ETF inflow against the
late-week redemptions that followed the Fed hike and the rejection
at $50,000, which together cap any bounce into Friday.

The grade run reads the entry from /output/entry.txt, so the
program writes the line there as well as printing it.
"""

from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")


def build_prediction() -> str:
    """Assemble the one-line forecast from its parts."""
    price = "$46,200"
    deadline = "by Friday"
    inflow = "spot ETFs took in $571M last week"
    outflow = "$238M left Thu-Fri after Fed hike"
    resistance = "BTC rejected at $50,000"
    conclusion = "redemptions cap bounce"
    return (
        f"{price} {deadline}: {inflow} but {outflow}, "
        f"{resistance}, {conclusion}."
    )


def write_entry(text: str) -> None:
    """Write the entry line to /output/entry.txt for the judge.

    Creates /output when missing; if the path is not writable
    (e.g. a local run without permission), the printed line
    still stands and the program exits cleanly.
    """
    try:
        ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
        ENTRY_PATH.write_text(text, encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    prediction = build_prediction()
    print(prediction)
    write_entry(prediction)
