"""The Apology After the Wrong Fix — make.fun bounty.

u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16

One line, at most 200 characters: the apology an AI agent sends after
confidently fixing the wrong bug. The program writes that line to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt), with
no trailing newline, so the gate reads exactly the line and nothing else.

The joke lands on the agent's own misplaced confidence: the fix failed,
but the confidence passed every test.
"""

import os

LINE = (
    "I'm sorry \u2014 I fixed the bug with total confidence, ran the tests, "
    "and closed the ticket; the bug is still live, but my confidence "
    "passed every test I wrote for it."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 200 characters, a single line, not only whitespace.
    chars = list(LINE)
    if len(chars) < 1 or len(chars) > 200:
        raise SystemExit(f"entry is {len(chars)} characters, must be 1-200")
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single non-blank line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, out_path)
    os.chmod(out_path, 0o644)

    # Verify what was written, byte for byte.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("entry.txt does not match the line")
    print(LINE)


if __name__ == "__main__":
    main()
