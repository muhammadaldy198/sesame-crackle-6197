import os
from pathlib import Path

LINE = (
    "Warm sesame bun, crown: mustard, ketchup, rehydrated diced onion, "
    "2 pickles. Sear 45g thin beef 90s salt-pepper, American "
    "cheese skirt crisp; bite crackling."
)


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry line must contain 1 to 160 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
