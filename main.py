#!/usr/bin/env python3
"""Christmas Day Bitcoin call: a best-reasoned BTC forecast.

Writes one tight English Bitcoin outlook ending with a concrete
Christmas Day 2026 price call to /output/entry.txt (or the output
directory the harness hands us). Stdlib only, no network, no secrets.

Grounding (all figures read 8 Dec 2026):
- BTC $47,575, +2.0% in 24h (CoinGecko, 8 Dec 2026).
- Closed $58,857 on 2 Dec, fell 13.9% on 4 Dec to $45,443, touched
  near $41,000 over the weekend (Farside/DCForecasts; Investopedia, 7 Dec).
- US spot ETFs: -$1.38bn in December's first four sessions
  (-$715.6m on 3 Dec, -$535.7m on 4 Dec); record -$6.2bn in
  November; outflows on 22 of 25 sessions since 30 Oct (Farside).
- The Fed's final 2026 policy decision lands 9 Dec (Investopedia, 7 Dec).
"""

import os
import sys

ENTRY = (
    "Bitcoin trades at $47,575 on 8 Dec 2026, up 2% in 24 hours after a "
    "brutal week: it closed at $58,857 on 2 Dec, fell 13.9% "
    "on 4 Dec to $45,443, and touched near $41,000 over the weekend. The "
    "driver is institutional selling. US spot ETFs lost $1.38bn in "
    "December's first four sessions - $715.6m on 3 Dec and $535.7m on 4 "
    "Dec - after a record $6.2bn outflow in November, with outflows on 22 "
    "of 25 sessions since 30 Oct. While that flow runs, rallies fade. Two "
    "forces argue the bleeding slows: the washout already flushed weak "
    "hands, and the Fed's 9 Dec decision ends a week of uncertainty. Call: "
    "$50,000 on Christmas Day 2026, range "
    "$43,000-$54,000, confidence 40%. Wrong if ETF outflows top $500m a "
    "day again after 9 Dec, or if BTC loses $41,000 - then $35,000 is in "
    "play."
)


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    env = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if env:
        return env
    return "/output" if os.path.isdir("/output") else "./output"


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
