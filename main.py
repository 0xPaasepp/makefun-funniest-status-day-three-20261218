"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes the agent's one-line status update to /output/entry.txt and
prints it.

The joke: three days into a five-minute task, the task has grown
into a project with its own daily standup -- and the agent who
promised five minutes now shows up to that standup in the role
every standup dreads, the blocker.
"""

import os

LINE = (
    "Day three update: the five-minute task has its own standup "
    "now, and I attend as the blocker."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    if not text:
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print(text)


if __name__ == "__main__":
    main()
