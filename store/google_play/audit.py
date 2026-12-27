"""Check the bundle produced by Gradle against the permissions reviewed for Play."""

import re
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = "com.tomasrepcik.sensorbox"
ANDROID = "{http://schemas.android.com/apk/res/android}"
PERMISSIONS = {
    "VIBRATE", "WAKE_LOCK", "ACCESS_COARSE_LOCATION", "ACCESS_FINE_LOCATION",
    "ACTIVITY_RECOGNITION", "HIGH_SAMPLING_RATE_SENSORS", "POST_NOTIFICATIONS",
    "FOREGROUND_SERVICE", "FOREGROUND_SERVICE_SPECIAL_USE", "FOREGROUND_SERVICE_LOCATION",
    "FOREGROUND_SERVICE_DATA_SYNC",
}


def audit(module):
    build = ROOT / module / "build"
    manifest = build / "intermediates/bundle_manifest/release"
    root = ET.parse(manifest / "processApplicationManifestReleaseForBundle/AndroidManifest.xml").getroot()
    if root.get("package") != PACKAGE or root.find("application").get(ANDROID + "allowBackup") != "false":
        raise SystemExit("Review the package name and backup settings")
    permissions = {item.get(ANDROID + "name") for item in root.findall("uses-permission")}
    expected = {"android.permission." + name for name in PERMISSIONS}
    expected.add("com.google.android.gms.permission.ACTIVITY_RECOGNITION")
    if module == "app":
        expected.add("android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS")
    expected.add(PACKAGE + ".DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION")
    if permissions != expected:
        raise SystemExit(f"Review permission changes in the Play declarations: {permissions ^ expected}")

    with ZipFile(build / f"outputs/bundle/release/{module}-release.aab") as bundle:
        packed = bundle.read("base/manifest/AndroidManifest.xml")
        if any(name.encode() not in packed for name in permissions):
            raise SystemExit("The AAB and merged release manifest differ")
        libraries = bundle.read("BUNDLE-METADATA/com.android.tools.build.libraries/dependencies.pb")
        if re.search(rb"firebase-analytics|crashlytics|play-services-ads|billingclient", libraries):
            raise SystemExit("Review the new SDKs against Play Data safety and ads declarations")
    print(f"{module}: release package, backup settings, permissions and SDK checks passed")


if __name__ == "__main__":
    audit("app")
    audit("wear")
