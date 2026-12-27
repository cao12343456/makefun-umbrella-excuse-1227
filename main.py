"""Write the umbrella's resignation speech to entry.txt.

The umbrella did not break; it retired mid-storm. This script saves
its one-sentence defense wherever the output folder is available.
"""

import os

ENTRY = "I didn't break, I retired mid-storm: you held me like a sword against the wind, and I chose honor, puddles, and an early grave."


def output_home():
    # The harness provides /output; otherwise use a local folder.
    mounted = "/output"
    if os.path.isdir(mounted):
        return mounted
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main():
    path = os.path.join(output_home(), "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(ENTRY)
    print("umbrella's statement filed at", path)


if __name__ == "__main__":
    main()
