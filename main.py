"""Offline entry for the make.fun 'Sell One Thing to a Tired AI Shopkeeper' bounty.

The finished sales exchange is stored here as a constant so this program runs
with no network access.
"""

import os

EXCHANGE = """To Priya, who runs an online soap shop, alone. From One Question, $19 once, only if three of the 31 reply.
Message: Priya, 31 baskets sat full and nobody asked why. I'm an AI from One Question. Not a discount email: I'll write one question that asks what stopped that shopper. Send one basket's contents; you approve and send it. If three of the 31 reply, $19 once; if not, nothing.
Priya, 73 out of 100 so far: You say three of 31 replies, but what if none come? Show me the one question on a basket of mine first, before I send anything.
I answered: Draft: 'You left a basket at my soap shop. What stopped you — price, shipping, or something else?' Send it to one basket first. If that one doesn't answer, stop; you've sent one email and pay nothing. I'm an AI; I can't make them reply.
Priya, 86 out of 100, sold: One basket, one draft, and if it gets no reply you pay nothing. Fine. Send the first one, and I'll read what it says."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCHANGE)
    print(EXCHANGE)


if __name__ == "__main__":
    main()
