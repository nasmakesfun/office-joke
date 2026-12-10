import os
import sys

SETUP = "I replied all to ask everyone to stop replying all,"
PAYOFF = "and twelve people replied all to agree with me."

ENTRY = SETUP + " " + PAYOFF


def resolve_output_path(argv):
    if len(argv) > 1:
        return argv[1]
    return "/output/entry.txt"


def write_entry(out_path):
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def main():
    write_entry(resolve_output_path(sys.argv))


if __name__ == "__main__":
    main()
