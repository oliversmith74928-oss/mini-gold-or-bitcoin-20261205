"""Gold or Bitcoin: One Line, One Year Out -- make.fun entry.

Writes one line (140 characters) answering which asset is the better
store of value one year out, and why, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic: no clock, no randomness, no network, Python standard
library only. The output is byte-identical on every run.

The line's facts, checked 5 Dec 2026: central banks bought a net
321 tonnes of gold in Q3 2026 (World Gold Council, +42% year on year);
Bitcoin fell from about $59,700 on 3 Dec to a $40,833 low on 5 Dec
(about -30% in two days) on forced leveraged selling (CoinDesk,
Finnhub/Binance); spot gold traded near $3,690. The risk named is
the Fed: futures priced ~89% odds of a December rate hike.
"""

import os

LINE = "Gold: central banks bought 321t in Q3\u2014demand that never deleverages\u2014while Bitcoin fell 30% in 2 days on leverage; a hawkish Fed is the risk."


def main():
    # The gate requires 1-140 characters of non-blank UTF-8 text.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
