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


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
