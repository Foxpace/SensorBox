"""Render the production Android logo at Play sizes, without a launcher mask."""

import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

PACK = Path(__file__).resolve().parent
LOGO = PACK.parents[1] / "shared-resources/branding/drawable/ic_sensorbox_logo.xml"
ANDROID = "{http://schemas.android.com/apk/res/android}"


def draw_logo(svg, size, x, y):
    vector = ET.parse(LOGO).getroot()
    width = vector.attrib[ANDROID + "viewportWidth"]
    height = vector.attrib[ANDROID + "viewportHeight"]
    logo = ET.SubElement(svg, "svg", x=str(x), y=str(y), width=str(size), height=str(size),
                         viewBox=f"0 0 {width} {height}")
    for path in vector.findall("path"):
        fill = path.attrib[ANDROID + "fillColor"]
        ET.SubElement(logo, "path", {
            "d": path.attrib[ANDROID + "pathData"],
            "fill": "none" if fill == "#00000000" else fill,
            "stroke": path.get(ANDROID + "strokeColor", "none"),
            "stroke-width": path.get(ANDROID + "strokeWidth", "0"),
        })


def render(svg, output):
    png = subprocess.check_output(["resvg", "--resources-dir", str(PACK), "-", "-c"], input=ET.tostring(svg))
    subprocess.run(["magick", "-", "-strip", output], input=png, check=True)


if __name__ == "__main__":
    icon = ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512">'
                         '<rect width="512" height="512" fill="white"/></svg>')
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    draw_logo(icon, 400, 56, 56)
    render(icon, f"PNG32:{PACK}/assets/app-icon-512.png")
    feature = ET.parse(PACK / "source/feature.svg").getroot()
    draw_logo(feature, 344, 340, 78)
    render(feature, f"PNG24:{PACK}/assets/feature-graphic-1024x500.png")
