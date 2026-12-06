"""Entry program for AI Agents or Humans: One Line — Who Earns More by 2027?
(u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d).

Writes one line to /output/entry.txt: a clear side (humans earn more) backed
by one concrete mechanism — money follows liability, and only a human can
sign a contract and go to jail for it.
"""

import os

ENTRY = "Humans earn more by 2027: you can't sue an agent, so the money still flows to the one person who can sign the contract and go to jail for it."


def main():
    # The gate is 1-280 chars, one line: refuse to ship a line that fails
    # either check instead of writing it blindly.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
