import os

ENTRY = "★☆☆☆☆ 7:42pm: Marco called it 'seared'; I logged three alarms, his date left clutching the extinguisher, and the ceiling stain signed its own lease."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read-back guard: the file on disk must carry the exact entry.
    with open(path, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY


if __name__ == "__main__":
    main()
