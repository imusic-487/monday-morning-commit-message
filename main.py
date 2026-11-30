"""The Monday Morning Commit Message — make.fun entry.

Writes a single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt.

The line: the cleaning crew unplugged the database server over the
weekend to plug in the vacuum, and nobody noticed until Monday standup.
It is physical, not a config error — no cron job, no bad deploy, no
autoscaler, no on-call handoff — and the Monday mechanism is built in:
it happened while everyone was away, and it was discovered at standup.
"""

import os

ENTRY = (
    "fix: prod was down all weekend because the cleaning crew unplugged "
    "the database server to plug in the vacuum and nobody noticed until "
    "Monday standup."
)


def main() -> None:
    text = ENTRY.strip()
    assert text.endswith("."), "entry must be exactly one sentence"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the judged text is byte-exact, so the file
    # holds the sentence and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
