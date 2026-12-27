# SensorBox on Google Play

Review the [en-GB listing](listing-en-GB.md), [artwork and upload order](asset-notes.md), [Console draft](play-console-answers.md), [privacy policy](https://tomasrepcik.dev/sensorbox/privacy-policy) and [Google requirements](policy-references.md).

## Build and check

From the repository root, use Python 3 for staging, ImageMagick 7 and resvg for artwork, and Android SDK 37 with JDK 25 for Gradle.

```sh
./gradlew testDebugUnitTest :app:validateDebugScreenshotTest :wear:validateDebugScreenshotTest
store/google_play/prepare.sh
./gradlew :app:assembleRelease :app:bundleRelease :wear:assembleRelease :wear:bundleRelease
python3 store/google_play/audit.py
```

After UI changes, run `./gradlew :app:updateDebugScreenshotTest :wear:updateDebugScreenshotTest`, review the references, then run the checks above. Commit the reviewed PNGs and listing. CI uses `python3 store/google_play/metadata.py` to validate the text and PNGs and stage only the named files under `build/google-play/metadata`.

## Release

Set Actions secrets `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS` and `KEY_PASSWORD` for the registered upload key. Set `GOOGLE_PLAY_SERVICE_ACCOUNT_BASE64` to the encoded service account JSON with release and store listing access for `com.tomasrepcik.sensorbox`.

The [release workflow](../../.github/workflows/release.yml) uses the commit’s UTC date and hour followed by the run number. Pushes and manual runs on `master` publish signed APKs and bundles on GitHub. Only pushes run [Fastlane](../../fastlane/Fastfile) with `bundle exec fastlane android internal`. The **main listing** changes at app level, including replacement of differing screenshots. The releases remain drafts.

Phone version codes start at 2,000,000 plus twice the run number. Wear OS uses the next code. Confirm the first pair exceeds prior Play codes. The phone edit uses `AAB_PATH` on `internal` and includes both screenshot sets. The next edit uses `WEAR_AAB_PATH` on `wear:qa`. If only Wear fails, check the phone draft before retrying and reuse the signed watch bundle on its own.

The legacy `release_android.sh` remains available for local signing and bundle-only uploads. Its time-based defaults predate CI. Supply explicit unused version codes for Play and avoid mixing release sequences. `prepare.sh` also refreshes the existing `fastlane/metadata` mirror for local users. CI reads only the staged files.

**Before submission**, confirm the Wear track, service declarations and Data safety answers for both bundles.

In Play Console, enter the [privacy URL](https://tomasrepcik.dev/sensorbox/privacy-policy), confirm the publisher fields and declarations, and check the Play-signed build before submitting for review. These steps remain manual.
