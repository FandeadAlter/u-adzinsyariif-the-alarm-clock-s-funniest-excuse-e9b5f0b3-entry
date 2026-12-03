LINE = "I did ring — you just hit snooze with the confidence of a man defusing me."
LIMIT = 100


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT
    assert "\n" not in LINE
    assert LINE == LINE.strip() and LINE
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
