#!/bin/sh

set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPOSITORY_ROOT=$(CDPATH= cd -- "$SCRIPT_DIR/../.." && pwd)
OUTPUT_DIR="$SCRIPT_DIR/assets"
PHONE_OUTPUT_DIR="$OUTPUT_DIR/phone"
WEAR_OUTPUT_DIR="$OUTPUT_DIR/wear"
PHONE_SOURCE_DIR="$REPOSITORY_ROOT/app/src/screenshotTestDebug/reference/com/tomasrepcik/sensorbox/navigation/ReadmePhoneScreenshotPreviewsKt"
WEAR_SOURCE_DIR="$REPOSITORY_ROOT/wear/src/screenshotTestDebug/reference/com/tomasrepcik/sensorbox/home/ReadmeWearScreenshotPreviewsKt"

for tool in magick resvg python3; do
    command -v "$tool" >/dev/null 2>&1 || { echo "Install $tool" >&2; exit 1; }
done

find_source() {
    directory=$1
    pattern=$2
    source=$(find "$directory" -maxdepth 1 -type f -iname "$pattern" -print -quit)
    if [ -z "$source" ]; then
        echo "Missing screenshot source: $directory/$pattern" >&2
        exit 1
    fi
    printf '%s\n' "$source"
}

prepare_phone() {
    source=$1
    destination=$2
    magick "$source" \
        -resize 864x1920 \
        -gravity center \
        -background '#101010' \
        -extent 1080x1920 \
        -alpha off \
        -strip \
        "PNG24:$destination"
}

prepare_wear() {
    source=$1
    destination=$2
    magick "$source" -alpha off -strip "PNG24:$destination"
}

mkdir -p "$PHONE_OUTPUT_DIR" "$WEAR_OUTPUT_DIR"
python3 "$SCRIPT_DIR/artwork.py"

prepare_phone \
    "$(find_source "$PHONE_SOURCE_DIR" 'readmeSourceSelection_*.png')" \
    "$PHONE_OUTPUT_DIR/01-choose-sources.png"
prepare_phone \
    "$(find_source "$PHONE_SOURCE_DIR" 'readmeRecordingSetup_*.png')" \
    "$PHONE_OUTPUT_DIR/02-configure-recording.png"
prepare_phone \
    "$(find_source "$PHONE_SOURCE_DIR" 'readmeIntroPrivacy_*.png')" \
    "$PHONE_OUTPUT_DIR/03-local-private-recording.png"
prepare_phone \
    "$(find_source "$PHONE_SOURCE_DIR" 'readmeIntroStorage_*.png')" \
    "$PHONE_OUTPUT_DIR/04-choose-recording-archive.png"

prepare_wear \
    "$(find_source "$WEAR_SOURCE_DIR" 'readmeWearDashboard_*.png')" \
    "$WEAR_OUTPUT_DIR/01-dashboard.png"
prepare_wear \
    "$(find_source "$WEAR_SOURCE_DIR" 'wearRecordSelection_*.png')" \
    "$WEAR_OUTPUT_DIR/02-choose-sources.png"
prepare_wear \
    "$(find_source "$WEAR_SOURCE_DIR" 'WearActiveRecording_*.png')" \
    "$WEAR_OUTPUT_DIR/03-active-recording.png"
prepare_wear \
    "$(find_source "$WEAR_SOURCE_DIR" 'readmeWearLivePicker_*.png')" \
    "$WEAR_OUTPUT_DIR/04-live-sensor.png"

"$REPOSITORY_ROOT/scripts/validate_assets.sh" "$SCRIPT_DIR"

python3 "$SCRIPT_DIR/metadata.py"

# Keep existing local Supply users on the same reviewed copy and images as CI.
staged="$REPOSITORY_ROOT/build/google-play/metadata/en-GB"
mirror="$REPOSITORY_ROOT/fastlane/metadata/android/en-GB"
mkdir -p "$mirror/images"
cp "$staged"/*.txt "$mirror/"
cp "$staged"/images/*.png "$mirror/images/"
for device in phoneScreenshots wearScreenshots; do
    mkdir -p "$mirror/images/$device"
    index=1
    for image in "$staged/images/$device"/*.png; do
        cp "$image" "$mirror/images/$device/${index}_en-GB.png"
        index=$((index + 1))
    done
done
