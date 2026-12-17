"""Write the cold-email subject line formula entry."""
import os
from pathlib import Path

ENTRY = (
    "Formula: [Name], [specific leak] costing you [metric]? [Similar company] "
    "fixed it in [timeframe] — open to [tiny ask]? Example: Maya, checkout "
    "drop-off costing you sales? Bloom fixed it in 3 weeks — open to 12 minutes?"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
