"""Roast my Wi-Fi: one line, no mercy."""
from pathlib import Path

# One line, zero mercy — the router knows what it did.
ENTRY = "My Wi-Fi has full bars and zero shame: it drops every call, buffers at the loading screen, and only works if I stand in the one corner where the router can see me suffer."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
