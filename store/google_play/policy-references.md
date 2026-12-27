# Google Play references

Checked 27 December 2026.

- [Listing fields](https://support.google.com/googleplay/android-developer/answer/9859152?hl=en) allow 30 characters for the name, 80 for the short description and 4,000 for the full description.
- [Preview assets](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en) and [icon design](https://developer.android.com/distribute/google-play/resources/icon-design-specifications) cover the 512 × 512 RGBA icon, 1024 × 500 RGB feature graphic and two to eight phone screenshots. This pack uses four 1080 × 1920 images. The 15 MiB feature graphic limit is a local check.
- [App review](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en) and [content ratings](https://support.google.com/googleplay/android-developer/answer/9859655?hl=en) cover app access, audience and the rating questionnaire.
- [User data](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en), [sensitive permissions](https://support.google.com/googleplay/android-developer/answer/9888170?hl=en) and [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en) cover disclosure, SDKs and user-directed transfers.
- [Fastlane Supply](https://docs.fastlane.tools/actions/upload_to_play_store/) stages [listing text](https://developers.google.com/android-publisher/api-ref/rest/v3/edits.listings) and [images](https://developers.google.com/android-publisher/api-ref/rest/v3/edits.images) in the release edit.
- Wear OS requires at least one unframed square screenshot of the UI at 384 × 384 or larger. See [preview assets](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en) and [Wear OS tracks](https://developers.google.com/android-publisher/tracks).
- Review the [foreground service declarations](https://support.google.com/googleplay/android-developer/answer/13392821?hl=en) and [core Play services disclosures](https://developers.google.com/android/guides/play-data-disclosure). Check Location and Wearable separately.
