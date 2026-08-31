# QR Code Generator

A simple CLI tool to generate QR codes with customizable options.

## Installation

### Using uv (recommended)
```bash
uv sync
```

### Using pip
```bash
pip install -e .
```

For development with test dependencies:
```bash
uv sync --dev
# or
pip install -e ".[dev]"
```

## Usage

```bash
# Basic usage
python main.py "https://example.com"

# With options
python main.py "https://example.com" -o my_qr.png --version 5 --error-correction M --box-size 12 --border 4 --fill-color blue --back-color white

# Show help
python main.py --help
```

### Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `data` | (positional) | Data to encode (URL, text, etc.) | Required |
| `--output` | `-o` | Output filename | `qrcode.png` |
| `--version` | | QR version 1-40 (size) | `1` |
| `--error-correction` | | Error correction: L, M, Q, H | `L` |
| `--box-size` | | Box size in pixels | `10` |
| `--border` | | Border thickness in boxes | `4` |
| `--fill-color` | | QR code color | `black` |
| `--back-color` | | Background color | `white` |

## Running Tests

```bash
# Run all tests
uv run pytest tests/ -v

# Run with coverage
uv run pytest tests/ --cov=main --cov-report=term-missing
```

## Project Structure

```
qr-code-generator/
├── main.py           # CLI entry point
├── pyproject.toml    # Project configuration
├── tests/
│   └── test_main.py  # Unit tests
├── .venv/            # Virtual environment (created by uv)
├── uv.lock           # Locked dependencies
└── README.md         # This file
```

## Dependencies

- **qrcode[pil]** - QR code generation with Pillow support
- **pytest** - Testing framework (dev dependency)

## Pre-commit Hooks

Install pre-commit for code quality:

```bash
# Install pre-commit
uv add --dev pre-commit

# Install the git hooks
uv run pre-commit install

# Run manually on all files
uv run pre-commit run --all-files
```

## Python Version

Requires Python 3.12 or higher.
