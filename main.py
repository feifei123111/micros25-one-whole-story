STORY = "The night before his execution, the old hangman received a pardon \u2014 signed by the son of the first man he had ever hanged, who wrote: 'You carried my father's last words home. Now I carry yours.'"


def main():
    import pathlib

    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
