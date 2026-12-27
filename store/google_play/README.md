# SensorBox listing and artwork

[English listing](listing-en-GB.md) · [Asset notes](asset-notes.md)

## Build and check

From the repository root, use Python 3 for staging, ImageMagick 7 and resvg for artwork, and Android SDK 37 with JDK 25 for Gradle.

```sh
./gradlew testDebugUnitTest :app:validateDebugScreenshotTest :wear:validateDebugScreenshotTest
store/google_play/prepare.sh
./gradlew :app:assembleRelease :app:bundleRelease :wear:assembleRelease :wear:bundleRelease
python3 store/google_play/audit.py
```

After UI changes, run `./gradlew :app:updateDebugScreenshotTest :wear:updateDebugScreenshotTest`, review the references, then run the checks above. Run `python3 store/google_play/metadata.py` to check the listing and images without regenerating them.

`prepare.sh` also refreshes the copies under `fastlane/metadata`.
