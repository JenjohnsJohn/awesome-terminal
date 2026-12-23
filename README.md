# awesome-terminal

**Developer preview · MIT**

## Purpose

Wrap plain terminal text by display width without losing words. This original, compact exercise turns the curated reading path into a reproducible invariant.

## Official reading path

- [POSIX terminal interface](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap11.html)
- [Python terminal size](https://docs.python.org/3/library/shutil.html#shutil.get_terminal_size)

## Reproduce

Prerequisite: Python 3.12 or later.

```sh
python -m unittest -v
```

The tests use synthetic inputs, require no credentials and make no network calls.

## Example

Run the test command, change one synthetic input in `test_app.py`, and rerun it to observe the documented invariant and rejection behavior.

## Limitations

The exercise handles plain ASCII-like words only. It does not interpret ANSI escapes, Unicode grapheme width, terminal resizing, shells or interactive input.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

