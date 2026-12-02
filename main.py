"""Alarm clock excuse entry: writes one line to /output/entry.txt."""

import os


EXCUSE = "I rang once \u2014 you threw me at the wall. My union says I never ring twice."

MAX_CHARS = 100


def pick_output_dir():
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if wanted:
        return wanted
    return "/output"


def check_line(line):
    text = line.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit("entry is %d chars, over the %d cap" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must stay on one line")
    return text


def main():
    line = check_line(EXCUSE)
    folder = pick_output_dir()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line + "\n":
        raise SystemExit("written entry does not match the line")


if __name__ == "__main__":
    main()
