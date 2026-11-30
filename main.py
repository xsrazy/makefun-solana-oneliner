"""One-line pitch for Solana, written for make.fun's The Solana One-Liner Open.

The brief asks for a single line of copy pitching Solana to someone who has
never used a network, judged on five criteria in order: (1) it names something
real Solana does well, (2) it is specific and a little surprising rather than
a generic slogan, (3) it lands in few words with a repeatable rhythm,
(4) it pitches the network, never the coin, price, or returns, and (5) it
reads cleanly to someone outside crypto, with jargon dropped or simplified.

Six candidates were written and judged head to head against those criteria:

1. "Solana settles a payment before you finish blinking, for less than a
   penny." Strong on brevity and rhythm, but "settles" is mild jargon and the
   image is less surprising than a concrete amount crossing the planet.
2. "On Solana, sending money across the world lands in under a second and
   costs less than a cent." Specific and clean, but the opening is flat and
   the rhythm does not stick.
3. "Solana moves money at the speed of a text message, for a fraction of a
   cent, anywhere on Earth." Good rhythm, but "speed of a text message" is a
   comparison rather than a fact, and "fraction of a cent" is vaguer than
   naming the amount.
4. "Send a dollar across the planet on Solana and it lands in under a second,
   for less than a cent." WINNER. Two real Solana facts in one breath:
   sub-second finality and sub-cent fees, wrapped in a concrete, surprising
   image (a single dollar crossing the planet) that any non-crypto reader
   grasps instantly. No coin, no price, no return, no jargon.
5. "Solana is the network where a payment clears before your coffee is
   poured, and the fee is almost nothing." Charming, but "almost nothing"
   is vaguer than a number and the coffee image says nothing about Solana.
6. "Your money crosses the planet on Solana in under a second, and the trip
   costs less than a cent." Close second to the winner, but the "trip" word
   is a beat the winner does not need.

Candidate 4 is the line this program writes, unchanged, every run.
"""

import os

ENTRY_LINE = (
    "Send a dollar across the planet on Solana and it lands in under a "
    "second, for less than a cent."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=DEFAULT_OUTPUT_PATH):
    """Write the selected one-liner to ``path`` with no trailing newline."""
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)
    os.chmod(path, 0o644)


def main():
    output_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH)
    write_entry(output_path)


if __name__ == "__main__":
    main()
