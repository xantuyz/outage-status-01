"""3 A.M. outage status page: one calm line."""
import os
import sys

STATUS = (
    "We're down, we're on it, and the coffee is already scared: "
    "your data is safe, updates every 15 minutes, no action needed."
)
CAP = 140


def resolve_folder():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    assert 1 <= len(STATUS) <= CAP and "\n" not in STATUS
    folder = resolve_folder()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(STATUS + "\n")


if __name__ == "__main__":
    main()
