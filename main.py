import os


def main():
    line = "v0.9.1 — Flossing now daily. Dentist appointment in 6 days. Rollback scheduled for day 7."
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
        handle.flush()
        with open(handle.name, "r", encoding="utf-8") as verify_handle:
            verified_text = verify_handle.read().rstrip()
        assert 1 <= len(verified_text) <= 160


if __name__ == "__main__":
    main()
