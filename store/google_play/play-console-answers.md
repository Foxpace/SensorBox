# SensorBox Play Console draft

Check against both signed builds, all active versions and the live questionnaire. These answers stay out of Fastlane.

- **Listing** — Tools. Suggested tags include Utilities and Tools if available. No ads, sign-in or purchase flow.
- **Access** — On a phone, complete setup and select a writable folder. Choose an accelerometer, continue, start and stop recording. Open the saved measurement to inspect samples. No network or watch is needed for local recording. For a watch, select Record and choose an available sensor. Pair with a phone running SensorBox to test sync. Use test data because sync removes confirmed watch files.
- **Privacy** — Enter the [SensorBox URL](https://tomasrepcik.dev/sensorbox/privacy-policy). Verify the link during phone setup, in privacy settings and from the watch menu. The policy covers `com.tomasrepcik.sensorbox` on both devices.
- **Permissions** — GPS uses coarse and fine location. Activity detection uses Android and Play services activity recognition. High sampling rates support sensors. Notifications, vibration and wake locks support visible recording and alerts. The phone can request a battery optimisation exemption. The Android folder picker grants access to the chosen tree. Neither build requests background location or broad storage access.
- **Foreground services** — `specialUse` keeps a user-started sensor recording running with the screen off. `location` records selected GPS samples. `dataSync` transfers completed watch measurements. Interruption can lose samples or leave a transfer incomplete. Review eligibility and required evidence for each service and the battery exemption.
- **Data safety** — No publisher server, ads or Firebase SDKs found. Consider location, activity, notes, files, device metadata and diagnostics. Review paired transfers, Play services Location and Wearable SDK behaviour, user-selected storage and explicit log sharing before answering collection, sharing and encryption questions. No app account to delete.
- **Rating and special forms** — Sensor recording utility without a social feed, gambling, digital purchases or medical advice. Review health and activity declarations, location use, target ages and IARC responses. No news, finance or government functionality identified.

Publisher to confirm [support email and developer identity], [audience and distribution countries], [pricing], [rights] and [final SDK disclosures]. Privacy contact is contact@tomasrepcik.dev.
