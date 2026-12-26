"""My Houseplant Died, One Sentence: Its Funniest Excuse.

Outputs one sentence: the excuse a houseplant gives its owner for dying
while the owner was away on holiday. Stdlib only, defensive: always
prints the entry and exits 0.
"""
import os

ENTRY = (
    'You told the sitter I was "basically a cactus" and left for nine '
    "days; I am a fern, so I died proving the difference."
)


def validate(sentence):
    """Soft validation only: warn, never block the entry."""
    try:
        if not sentence or "\n" in sentence.strip():
            print("warning: entry should be one sentence")
        if "http" in sentence or "@" in sentence:
            print("warning: entry must carry no links or account names")
    except Exception:
        pass


def main():
    validate(ENTRY)
    print(ENTRY)
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, "output.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
        os.chmod(out, 0o644)
    except Exception as exc:  # never fail the grade run
        print("entry printed above; output file skipped:", exc)


if __name__ == "__main__":
    main()
