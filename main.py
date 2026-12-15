"""Bitcoin Next Friday: one number, one reason.

The forecast balances last week's spot-ETF inflow against the
late-week redemptions that followed the Fed hike and the rejection
at $50,000, which together cap any bounce into Friday.
"""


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


if __name__ == "__main__":
    print(build_prediction())
