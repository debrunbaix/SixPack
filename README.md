# SixPack

A statistical password analysis toolkit in Python, a modern reimplementation of [iphelix/pack](https://github.com/iphelix/pack).

SixPack takes a password list and gives you insights into its structure: common lengths, character sets used, class distribution, and Hashcat-compatible masks. It's designed to guide password cracking strategies and audit password policies.

## Why a new version?

The original `pack` was written for Python 2 and hasn't been actively maintained for years. SixPack brings the same ideas to a modern Python stack: type hints, streaming I/O that handles multi-gigabyte wordlists without blowing up memory, a clean separation between analysis logic and presentation, a Rich-powered terminal output, and a proper CLI built with Typer. It's also packaged as a real installable tool rather than a loose collection of scripts.

## Features

- **Modern CLI** built with [Typer](https://typer.tiangolo.com/) and [Rich](https://rich.readthedocs.io/)
- **Streaming analysis** handles multi-gigabyte wordlists with constant memory
- **Pack-compatible output** drop-in replacement for the original toolkit

## Installation

Requires Python 3.11+ and [uv](https://github.com/astral-sh/uv).

### Install globally (recommended)

```bash
uv tool install git+https://gitlab.com/debrunbaix/SixPack.git
```

The `sixpack` command is then available anywhere on your system.

To update later:

```bash
uv tool upgrade sixpack
```

### Install from a local clone (for development)

```bash
git clone https://gitlab.com/debrunbaix/SixPack.git
cd SixPack
uv sync
```

Run via `uv run sixpack`.

## Usage

### `statsgen`: analyze a password list

```bash
sixpack statsgen <file> [OPTIONS]
```

Options:

| Flag                        | Description                                 |
|-----------------------------|---------------------------------------------|
| `--minlength N`             | Minimum password length to include          |
| `--maxlength N`             | Maximum password length to include          |
| `-o`, `--output-masks FILE` | Save masks and frequencies to a CSV         |

#### Example

```bash
sixpack statsgen rockyou.txt --minlength 8 -o masks.csv
```

Sample output:

```
╭───────────────────────────────────────────────╮
│ 138 passwords analyzed from rockyou.txt       │
╰───────────────────────────────────────────────╯

         Length
╭────────┬───────┬───────╮
│ Length │ Share │ Count │
├────────┼───────┼───────┤
│     14 │   51% │    71 │
│     16 │   44% │    62 │
│     15 │    3% │     5 │
╰────────┴───────┴───────╯

             Character set
╭──────────────────────┬───────┬───────╮
│                  Set │ Share │ Count │
├──────────────────────┼───────┼───────┤
│ mixedalphaspecialnum │  100% │   138 │
╰──────────────────────┴───────┴───────╯

  Password complexity
╭─────────┬─────┬─────╮
│   Class │ Min │ Max │
├─────────┼─────┼─────┤
│   digit │   4 │   4 │
│   lower │   3 │   4 │
│   upper │   3 │   4 │
│ special │   3 │   4 │
╰─────────┴─────┴─────╯

                    Simple masks
╭──────────────────────────────────┬───────┬───────╮
│                             Mask │ Share │ Count │
├──────────────────────────────────┼───────┼───────┤
│     ?u?d?s?l?u?d?s?l?u?d?s?l?u?d │   50% │    70 │
│ ?u?d?s?l?u?d?s?l?u?d?s?l?u?d?s?l │   44% │    62 │
│   ?l?d?s?u?d?s?l?u?d?s?l?u?d?s?l │    3% │     5 │
│     ?l?d?s?u?l?d?s?u?l?d?s?l?u?d │    0% │     1 │
╰──────────────────────────────────┴───────┴───────╯
```

## Roadmap

SixPack will ultimately ship six commands, mirroring and extending the original `pack` toolkit:

- [x] **`statsgen`** password list statistics (lengths, charsets, complexity, masks)
- [ ] **`maskgen`** generate optimized Hashcat mask attacks from `statsgen` output
- [ ] **`policygen`** generate masks matching a password policy
- [ ] **`rulegen`** infer base words and Hashcat rules from passwords
- [ ] **new tools**

## Credits

Inspired by [iphelix/pack](https://github.com/iphelix/pack), the original Password Analysis and Cracking Kit.
