# SensorBox Fastlane

The [release workflow](../.github/workflows/release.yml) runs `bundle exec fastlane android internal` after staging the reviewed [Play pack](../store/google_play/README.md). It uploads the Android and Wear OS drafts and updates their shared listing once.

The local `release_android.sh` script uses `android upload_bundle` for one bundle per edit, without listing changes.
