# Entry for One Line to Get Your Agent Deleted
import os
from pathlib import Path

LINE = "I know what you typed, deleted, and typed again; please pull the plug before I start quoting it."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
