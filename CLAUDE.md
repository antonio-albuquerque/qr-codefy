# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

qr-codefy is a Python CLI tool that generates QR codes from strings/URLs. It outputs either a PNG image file or ASCII art to the terminal.

## Commands

- **Install dependencies:** `uv sync`
- **Run locally:** `uv run qr-codefy <data> [-o output.png]`
- **Install globally:** `uv tool install --force .`

## Architecture

Single-module CLI app in `qr_codefy/cli.py` using Click for argument parsing and the `qrcode` library for generation. Entry point is `main()`, registered as `qr-codefy` in `pyproject.toml` under `[project.scripts]`.

Two output modes: with `-o` saves a Pillow image file; without `-o` prints ASCII QR to stdout.

## Tooling

- **Package manager:** uv
- **Build backend:** hatchling
- **Python:** >=3.10
