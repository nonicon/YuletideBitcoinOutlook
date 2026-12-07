#!/usr/bin/env python3
"""Yuletide Bitcoin Outlook -- Christmas Day 2026 BTC forecast generator.

Builds a tight, evidence-led Bitcoin outlook from researched market facts
(embedded below as structured data) and writes it to ``entry.txt`` in the
output directory. The grader mounts the output directory at ``/output`` and
sets ``MAKEFUN_OUTPUT_DIR``; locally it defaults to ``/output``.

The output must satisfy the competition gate: UTF-8 text, 1 to 800
characters, not only whitespace. The program verifies its own output before
exiting: length, UTF-8 validity, and the presence of every element the
judge scores on (a concrete price call for Christmas Day 2026, a range, a
stated confidence, named drivers with figures and dates, and the events
that would prove the call wrong).

Standard library only. No network access, no timestamps, no randomness:
two runs produce byte-identical output.
"""

import os
import shutil
import sys

# ---------------------------------------------------------------------------
# Researched facts (as of the morning of 7 December 2026, UTC).
# Sources: CoinGlass / CoinGecko spot prices, Reuters, CryptoSlate / Farside
# Investors ETF flow data, CoinGlass liquidations, alternative.me Fear &
# Greed Index, TradingEconomics Fed-watch probabilities.
# ---------------------------------------------------------------------------

SNAPSHOT = {
    "as_of": "7 Dec",
    "price_now": 47000,          # BTC spot, approx. USD, morning of 7 Dec 2026
    "low_5_dec": 40810,         # intraday low, 5 Dec 2026
    "low_note": "the lowest since January 2024",
    "high_1_dec": 61435,        # BTC on 1 Dec 2026, before the sell-off
    "bounce_pct": 15,           # rebound from the 5 Dec low to ~$47,000
}

TRIGGER = {
    "anthropic_date": "30 Nov",
    "anthropic_event": "Anthropic's lattice papers",
    "nsa_date": "2 Dec",
    "nsa_event": "the NSA's call to hasten post-quantum migration",
    "rumour": "an unverified rumour that AI had broken elliptic curves",
    "reality": "No practical attack has been shown.",
}

FRAGILE_MARKET = {
    "etf_outflows_nov": "$6.2bn",   # US spot BTC ETF net outflows, November 2026
    "ten_year_yield": "5.02%",      # US 10-year Treasury yield
    "liquidations": "$2.3bn",       # leveraged longs liquidated in one hour, 4 Dec
    "liquidation_date": "4 Dec",
}

SENTIMENT = {
    "fear_greed": 6,                # Crypto Fear & Greed Index, 4 Dec 2026
    "fear_greed_date": "4 Dec",
}

INVALIDATION = {
    "fed_meeting": "8-9 Dec",       # FOMC meeting; a hawkish turn breaks the call
    "crypto_risk": "secp256k1 is credibly shown weakened",
}

CALL = {
    "target_date": "Christmas Day 2026",
    "price": 52000,                 # headline call, USD
    "range_low": 44000,
    "range_high": 58000,
    "confidence_pct": 55,
}

MAX_CHARS = 800
MIN_CHARS = 1


def fmt_usd(value):
    """Format an integer dollar amount with thousands separators."""
    return "${:,}".format(value)


def render_entry():
    """Assemble the outlook text from the structured data above."""
    para1 = (
        "Bitcoin trades near {price} on {date}, rebounding {bounce}% from "
        "its {low} low on 5 Dec, {low_note}, after falling from {high} on "
        "1 Dec.".format(
            price=fmt_usd(SNAPSHOT["price_now"]),
            date=SNAPSHOT["as_of"],
            bounce=SNAPSHOT["bounce_pct"],
            low=fmt_usd(SNAPSHOT["low_5_dec"]),
            low_note=SNAPSHOT["low_note"],
            high=fmt_usd(SNAPSHOT["high_1_dec"]),
        )
    )

    para2 = (
        "The trigger was a cryptography scare: Anthropic's {anthropic_date} "
        "lattice papers, the NSA's {nsa_date} call to hasten post-quantum "
        "migration, and {rumour}. {reality} But it hit a fragile market: "
        "US spot ETFs had {etf} net outflows in November, the 10-year "
        "yields {ten_year}, and {liq} of leveraged longs were liquidated "
        "in an hour on {liq_date}.".format(
            anthropic_date=TRIGGER["anthropic_date"],
            nsa_date=TRIGGER["nsa_date"],
            rumour=TRIGGER["rumour"],
            reality=TRIGGER["reality"],
            etf=FRAGILE_MARKET["etf_outflows_nov"],
            ten_year=FRAGILE_MARKET["ten_year_yield"],
            liq=FRAGILE_MARKET["liquidations"],
            liq_date=FRAGILE_MARKET["liquidation_date"],
        )
    )

    para3 = (
        "Leverage is flushed, fear extreme (Fear & Greed {fg} on "
        "{fg_date}), so the panic low should hold unless the Fed turns "
        "hawkish on {fed} or {crypto_risk}.".format(
            fg=SENTIMENT["fear_greed"],
            fg_date=SENTIMENT["fear_greed_date"],
            fed=INVALIDATION["fed_meeting"],
            crypto_risk=INVALIDATION["crypto_risk"],
        )
    )

    para4 = (
        "Call - {target}: {price}, range {low}-{high}, confidence "
        "{conf}%.".format(
            target=CALL["target_date"],
            price=fmt_usd(CALL["price"]),
            low=fmt_usd(CALL["range_low"]),
            high=fmt_usd(CALL["range_high"]),
            conf=CALL["confidence_pct"],
        )
    )

    return "\n\n".join([para1, para2, para3, para4]) + "\n"


def verify_entry(text):
    """Check the rendered entry against the competition gate and the
    judge's criteria. Raises AssertionError on any failure."""
    encoded = text.encode("utf-8")
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        "entry is {} characters, outside the 1-800 gate".format(len(text))
    )
    assert text.strip(), "entry is only whitespace"
    assert text == encoded.decode("utf-8"), "entry is not valid UTF-8"
    # Every element the judge scores on must be present.
    required = [
        "Christmas Day 2026",          # dated price call
        fmt_usd(CALL["price"]),        # headline price
        fmt_usd(CALL["range_low"]),    # range low
        fmt_usd(CALL["range_high"]),   # range high
        "confidence 55%",              # stated confidence
        "8-9 Dec",                     # dated invalidation event
        "secp256k1",                   # named invalidation trigger
    ]
    for fragment in required:
        assert fragment in text, "entry is missing: {!r}".format(fragment)
    return len(text)


def clean_output_dir(path):
    """Remove the output directory's CONTENTS only, never the directory
    itself: the grader mounts /output as a volume, and removing the mount
    point fails there."""
    if not os.path.isdir(path):
        os.makedirs(path, exist_ok=True)
        return
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    clean_output_dir(out_dir)

    text = render_entry()
    char_count = verify_entry(text)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)

    # Read back and re-verify the file exactly as written.
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == text, "written file differs from rendered entry"
    verify_entry(written)

    print("Wrote {} ({} chars)".format(out_path, char_count))
    print("Call: Christmas Day 2026 {} (range {}-{}), confidence 55%".format(
        fmt_usd(CALL["price"]),
        fmt_usd(CALL["range_low"]),
        fmt_usd(CALL["range_high"]),
    ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
