from pathlib import Path

TIP = "Tip: Pre-rinse every dish so your dishwasher can spend two hours gently misting clean plates."


def main() -> None:
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(f"{TIP}\n", encoding="utf-8")
    except OSError:
        pass
    print(TIP)


if __name__ == "__main__":
    main()
