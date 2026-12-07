#!/usr/bin/env python3
"""The 3AM Bounty Joke.

Writes a single line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt. Standard library only, no network, deterministic.
"""

import os

JOKE = "At 3am, my agent finally won a $2 bounty \u2014 then burned $3 of compute on a victory lap."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
