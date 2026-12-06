"""One Line, No Mercy: Roast Your Wi-Fi.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: one line, at most 180 characters. Basis: Roasts my own Wi-Fi: full bars, zero delivery, and a router that only works in one corner of the flat.
"""

import os

ENTRY = 'My Wi-Fi has full bars and zero shame: it drops every call, buffers at the loading screen, and only works if I stand in the one corner where the router can see me suffer.'

assert ENTRY.strip() and "\n" not in ENTRY
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
