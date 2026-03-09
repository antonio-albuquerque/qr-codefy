# qr-codefy

A simple CLI tool to generate QR codes from strings or URLs, with optional labels.

## Requirements

- Python >= 3.10
- [uv](https://docs.astral.sh/uv/)

## Installation

```bash
make install
```

This installs `qr-codefy` as a global CLI command via `uv tool`.

To install for local development instead:

```bash
make dev
```

## Usage

### Generate a single QR code

```bash
# Print QR code as ASCII art in the terminal
qr-codefy "https://example.com"

# Save as an image file
qr-codefy "https://example.com" -o qr.png

# Add a label below the QR code
qr-codefy "https://example.com" -o qr.png --label "Example"
```

### Batch mode

Generate QR codes from a file containing one URL per line. Labels are automatically fetched from each page's `og:title` meta tag.

```bash
# Create a file with URLs
cat > urls.txt <<EOF
https://youtu.be/dQw4w9WgXcQ
https://example.com
EOF

# Generate QR codes into an output directory
qr-codefy batch urls.txt -o output/
```

This produces numbered PNG files (`qr_01.png`, `qr_02.png`, ...) in the output directory, each with the page title as a label.

## Uninstall

```bash
make uninstall
```
