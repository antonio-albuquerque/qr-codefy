from pathlib import Path

import click
import qrcode
from PIL import Image, ImageDraw, ImageFont


class QRCodefy(click.Group):
    """Custom group that falls through to the default 'generate' command."""

    def parse_args(self, ctx: click.Context, args: list[str]) -> list[str]:
        # If the first arg isn't a known subcommand or --help, prepend 'generate'
        if args and args[0] not in self.commands and args[0] not in ("--help", "-h"):
            args = ["generate"] + args
        return super().parse_args(ctx, args)


@click.group(cls=QRCodefy)
def main() -> None:
    """QR code generator CLI."""


@main.command()
@click.argument("data")
@click.option("-o", "--output", type=click.Path(), help="Output image file path")
@click.option("--label", type=str, default=None, help="Label text to display below the QR code")
def generate(data: str, output: str | None, label: str | None) -> None:
    """Generate a QR code from DATA (a string or URL)."""
    if output:
        img = qrcode.make(data)
        if label:
            img = _add_label(img, label)
        img.save(output)
        click.echo(f"QR code saved to {output}")
    else:
        import sys

        qr = qrcode.QRCode()
        qr.add_data(data)
        qr.print_ascii(tty=sys.stdout.isatty())
        if label:
            click.echo(label)


@main.command()
@click.argument("file", type=click.Path(exists=True))
@click.option("-o", "--output-dir", type=click.Path(), default=".", help="Output directory for QR images")
def batch(file: str, output_dir: str) -> None:
    """Read URLs from FILE, fetch labels automatically, and generate QR codes."""
    from qr_codefy.fetch_labels import fetch_label

    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    with open(file) as f:
        urls = [line.strip() for line in f if line.strip()]

    for i, url in enumerate(urls, 1):
        click.echo(f"[{i}/{len(urls)}] Fetching label for {url}...")
        label = fetch_label(url)
        click.echo(f"  Label: {label}")

        img = qrcode.make(url)
        img = _add_label(img, label)
        filename = out / f"qr_{i:02d}.png"
        img.save(filename)
        click.echo(f"  Saved: {filename}")


def _add_label(qr_img: Image.Image, label: str) -> Image.Image:
    """Add a text label below the QR code image."""
    qr_img = qr_img.convert("RGB")
    qr_width, qr_height = qr_img.size

    font = ImageFont.load_default(size=max(20, qr_width // 15))
    bbox = font.getbbox(label)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    padding = 20
    new_height = qr_height + text_height + padding
    new_img = Image.new("RGB", (qr_width, new_height), "white")
    new_img.paste(qr_img, (0, 0))

    draw = ImageDraw.Draw(new_img)
    text_x = (qr_width - text_width) // 2
    text_y = qr_height + (padding - text_height) // 2
    draw.text((text_x, text_y), label, fill="black", font=font)

    return new_img
