import os
from pathlib import Path

ENTRY = (
    "Fry one egg in a spoonful of chili crisp until the whites lace and "
    "crisp, yolk still runny; the chili oil seasons every bite: spicy, "
    "crunchy, jammy, done in three minutes."
)
LIMIT = 199


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
