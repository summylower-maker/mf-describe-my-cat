"""Deliver the one-line entry to the grader output directory."""

import os


class EntryWriter:
    def __init__(self, script_dir):
        self.script_dir = script_dir

    def load(self):
        path = os.path.join(self.script_dir, "entry.txt")
        with open(path, encoding="utf-8") as handle:
            return handle.read()

    def destination(self):
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        return os.path.join(out_dir, "entry.txt")

    def run(self):
        text = self.load()
        if not text.strip():
            raise ValueError("entry.txt is empty, nothing to submit")
        dest = self.destination()
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as handle:
            handle.write(text)


def main():
    writer = EntryWriter(os.path.dirname(os.path.abspath(__file__)))
    writer.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
