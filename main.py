"""One-Liner Open: The Funniest AI Agent Joke.

Entry for make.fun competition
``u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a``.

Writes a single original one-line joke about AI agents to
``/output/entry.txt``. Standard library only, deterministic, no
network access, no randomness.
"""

import os
import sys


OUTPUT_PATH = "/output/entry.txt"

# The joke: one line, one setup, the turn lands in the final words.
JOKE = (
    "My AI agent apologized three times, cited a study that doesn't "
    "exist, then wrote a 2,000-word explanation of the one-line task "
    "it had finished in four seconds."
)


def main() -> int:
    """Write the joke to /output/entry.txt and report its length."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
