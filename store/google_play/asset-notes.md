# SensorBox assets

The release uses the two named graphics and numbered screens below. CI excludes the older image generation candidate and the local Fastlane mirror.

| File under `assets` | Alt text |
| --- | --- |
| app-icon-512.png | Round Sensor logo with four coloured traces on white |
| feature-graphic-1024x500.png | Blue, yellow, red and green traces cross a dotted grid around the Sensor logo |
| phone/01-choose-sources.png | GPS and phone sensors with selection boxes |
| phone/02-configure-recording.png | Recording archive, notes, start delay and duration |
| phone/03-local-private-recording.png | Setup page explaining where recordings stay |
| phone/04-choose-recording-archive.png | Documents/SensorBox selected as the recording folder |
| wear/01-dashboard.png | Watch menu with Record and Live sensor |
| wear/02-choose-sources.png | GPS and accelerometer selected on the watch |
| wear/03-active-recording.png | Three sources recording with a Stop button |
| wear/04-live-sensor.png | Accelerometer and gyroscope in the live sensor picker |

The icon comes from the shipping [Android vector](../../shared-resources/branding/drawable/ic_sensorbox_logo.xml). The [feature background](source/feature.svg) uses its trace colours. Both are project artwork. The phone and watch Compose test previews use fixture hardware labels and sample paths. They contain no personal recordings. Phone screens fit 1080 × 1920 without cropping. Watch screens retain the original 454 × 454 UI. Android renders the fonts.

Confirm artwork rights with the publisher. After a branding, UI or fixture change, follow the [regeneration steps](README.md) and review the images in order.
