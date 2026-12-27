"""Validate the reviewed listing and assemble the files Fastlane Supply reads."""

import re
import shutil
import struct
from pathlib import Path

PACK = Path(__file__).resolve().parent
ASSETS = PACK / "assets"
METADATA = PACK.parents[1] / "build/google-play/metadata"
FIELDS = (
    ("App name", "title", 30),
    ("Short description", "short_description", 80),
    ("Full description", "full_description", 4000),
)
LOCALE = "en-GB"
PHONE = ("01-choose-sources.png", "02-configure-recording.png",
         "03-local-private-recording.png", "04-choose-recording-archive.png")
WEAR = ("01-dashboard.png", "02-choose-sources.png", "03-active-recording.png", "04-live-sensor.png")


def listing(locale):
    source = (PACK / f"listing-{locale}.md").read_text(encoding="utf-8")
    fields = {}
    for label, name, limit in FIELDS:
        pattern = rf"^## {label} \((\d+)/{limit}\)\n\n```text\n(.+?)\n```$"
        matches = re.findall(pattern, source, re.MULTILINE | re.DOTALL)
        if len(matches) != 1:
            raise SystemExit(f"{locale}: expected one {label} block")
        count, value = matches[0]
        if value != value.strip() or "[" in value or "]" in value:
            raise SystemExit(f"{locale}: check whitespace and placeholders in {label}")
        if len(value) != int(count) or not 0 < len(value) <= limit:
            raise SystemExit(f"{locale}: {label} has {len(value)} characters, expected {count}/{limit}")
        fields[name] = value
    return fields


def validate_png(path, size, channels, max_mib):
    with path.open("rb") as image:
        header = image.read(26)
    if header[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR":
        raise SystemExit(f"Invalid PNG: {path}")
    width, height, depth, color = struct.unpack(">IIBB", header[16:])
    if (width, height) != size or depth != 8 or color != channels:
        raise SystemExit(f"Unexpected dimensions or color format: {path}")
    if path.stat().st_size > max_mib * 1024 * 1024:
        raise SystemExit(f"Image exceeds {max_mib} MiB: {path}")


def stage_screens(images, device, names, size):
    destination = images / f"{device}Screenshots"
    destination.mkdir()
    for name in names:
        source = ASSETS / device / name
        validate_png(source, size, 2, 8)
        shutil.copyfile(source, destination / name)
    print(f"Prepared {len(names)} {device} screenshots")


if __name__ == "__main__":
    fields = listing(LOCALE)
    if fields["title"] != "SensorBox":
        raise SystemExit("Unexpected app name")
    validate_png(ASSETS / "app-icon-512.png", (512, 512), 6, 1)
    validate_png(ASSETS / "feature-graphic-1024x500.png", (1024, 500), 2, 15)

    # Rebuild only the generated Supply tree so stale locales or fields cannot ship.
    if METADATA.exists():
        shutil.rmtree(METADATA)
    images = METADATA / LOCALE / "images"
    images.mkdir(parents=True)
    for name, value in fields.items():
        (images.parent / f"{name}.txt").write_text(value, encoding="utf-8")
    shutil.copyfile(ASSETS / "app-icon-512.png", images / "icon.png")
    shutil.copyfile(ASSETS / "feature-graphic-1024x500.png", images / "featureGraphic.png")
    stage_screens(images, "phone", PHONE, (1080, 1920))
    stage_screens(images, "wear", WEAR, (454, 454))
