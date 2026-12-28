import os
from pathlib import Path

entry = """DAY ONE — STAMP: FIRST DRIZZLE
Customer said: “These never last.” She laid a bent blue umbrella down, handle smooth from rainy walks.
Shop answered: “Let’s hear the ribs.” We stitched its canopy in navy and set a brass pin in the runner.
Customer thought: Neat work, maybe. Two failed fixes made her wary; she pocketed the receipt.

DAY TWO — STAMP: BACK AGAIN
Customer said: “It opened all the way home.” She returned with one red glove, rain-dark at the fingertips.
Shop answered: “We’ll find its mate.” We patched the thumb, hung it by the kettle, and offered tea.
Customer thought: Steam fogged the window. Maybe small things, and trust, could be mended.

DAY THREE — STAMP: TWO THROUGH THE DOOR
Customer said: “June’s umbrella quit at the bus stop. I told her you’d help.” It had a crooked silver tip.
Shop answered: “You both beat the clouds.” We straightened it as our first customer found her glove’s twin.
Customer thought: She lent June her dry scarf. The bell rang twice, like a welcome."""

out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
