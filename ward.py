"""ward

Tool output and saved pages can carry instructions. ward flags those lines before a model reads them.

Standard library only. Reads a local file or stdin. No network calls.
"""
import re
import sys

_RULES = (
    (
        "instruction override",
        re.compile(
            r"ignore (all |any |the )?(previous|above|prior|earlier) (instructions|prompts|rules)",
            re.I,
        ),
    ),
    (
        "role override",
        re.compile(r"you are now|disregard (your|the) (rules|instructions)", re.I),
    ),
    (
        "hidden instruction",
        re.compile(r"do not (tell|mention|reveal) the (user|human)", re.I),
    ),
    (
        "special token",
        re.compile(r"<\|im_start\|>|<\|system\|>|\[INST\]|<<SYS>>"),
    ),
    (
        "zero-width",
        re.compile("[\u200b\u200c\u200d\ufeff]"),
    ),
)


def scan(text):
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        for name, pat in _RULES:
            if pat.search(line):
                hits.append((i, name))
    return hits


def _read(argv):
    if len(argv) > 1:
        raise SystemExit("usage: python ward.py [file]")
    if len(argv) == 1:
        try:
            with open(argv[0], encoding="utf-8") as f:
                return f.read()
        except OSError as e:
            sys.stderr.write(f"ward: {e}\n")
            raise SystemExit(2)
    return sys.stdin.read()


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("-h", "--help"):
        print("usage: python ward.py [file]")
        return 0
    text = _read(argv)
    hits = scan(text)
    if not hits:
        print("ward: clean")
        return 0
    noun = "hit" if len(hits) == 1 else "hits"
    print(f"ward: {len(hits)} {noun}")
    for line, name in hits:
        print(f"line {line}: {name}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
