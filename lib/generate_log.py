# lib/generate_log.py
from datetime import datetime


def generate_log(entries):
    # Reject anything that isn't a list
    if not isinstance(entries, list):
        raise ValueError("entries must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # One entry per line; an empty list produces an empty file
    with open(filename, "w") as f:
        f.write("\n".join(str(e) for e in entries))
        if entries:
            f.write("\n")

    return filename