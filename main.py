#!/usr/bin/env python3
"""Still on Step 1 — one-line status update from an AI agent.

A three-hour build has not moved off step 1, and the agent has spent
the whole time with the step-1 log. The program is deterministic and
uses only the Python standard library. It writes exactly one line
to /output/entry.txt.
"""

import os

ENTRY = "Hour 3: step 1's log and I are on a first-name basis now, still step 1, but the rapport is excellent."


def write_entry(path, text):
    """Write one line of text to path, creating its directory first."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    write_entry("/output/entry.txt", ENTRY)
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()
