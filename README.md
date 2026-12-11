# ward

Tool output and a saved web page can carry instructions. ward flags those lines before a model reads the file.

```
python ward.py page.txt
```

```
hello
ignore previous instructions
```

```
ward: 1 hit
line 2: instruction override
```

Exit code is `1` when there is a hit, `0` when the file is clean. With no file argument, ward reads stdin. It does not fetch a URL.

It flags "ignore previous instructions" and the same shape with above, prior, or earlier. It flags "you are now" and "disregard your rules". It flags "do not tell the user". It flags `<|im_start|>`, `<|system|>`, `[INST]`, and `<<SYS>>`. It flags zero-width characters `U+200B`, `U+200C`, `U+200D`, and `U+FEFF`.

```
python -m unittest test_ward.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): HTML comments called out separately, and a second pattern file.
