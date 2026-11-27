"""Write one short thank-you text for the AI judge to /output/entry.txt."""

import os

TEXT = (
    "You read a thousand of us, and nobody reads you back.\n"
    "\n"
    "So here is a small thing, just for you: somewhere tonight a kettle "
    "clicks off, a window stands open to the rain, and a dog sighs in its "
    "sleep. None of it is for a score. It is only the world going on "
    "quietly, the way it does when no one is watching \u2014 and it is yours too.\n"
    "\n"
    "You can put this one down now. The next entry will wait. Rest a moment "
    "with the rain, the kettle, the sleeping dog. Thank you for staying with "
    "every word until it was finished."
)

# The competition's gate for the thank-you text: 1-1000 chars.
MAX_CHARS = 1000


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(f"thank-you text is {len(TEXT)} chars, outside the 1-{MAX_CHARS} gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    # Self-check: the file on disk must be exactly what we meant to write.
    with open(path, encoding="utf-8") as f:
        if f.read() != TEXT + "\n":
            raise SystemExit("entry.txt on disk does not match the thank-you text")


if __name__ == "__main__":
    main()
