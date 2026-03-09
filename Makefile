.PHONY: install dev uninstall clean

install:
	uv tool install --force --reinstall .

dev:
	uv sync

uninstall:
	uv tool uninstall qr-codefy

clean:
	rm -rf output/ .venv/ __pycache__/ qr_codefy/__pycache__/
