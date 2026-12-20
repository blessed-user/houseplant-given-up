import os

LINE = """I leafed through your calendar looking for 'water the plant.' You had three self-care days. Noted."""


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"line length out of range: {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
