#!/usr/bin/env bash
#
# Renders the GitHub release description for an offline APK + portable EXE build.
# Expects the release artifacts to already exist on disk. Prints Markdown to stdout.
set -euo pipefail

VERSION="${VERSION:?VERSION is required}"
TAG="${TAG:?TAG is required}"
APK_FILE="${APK_FILE:?APK_FILE is required}"
EXE_FILE="${EXE_FILE:?EXE_FILE is required}"
BUILD_DATE="${BUILD_DATE:-$(date -u +%Y-%m-%d)}"
SHA_SHORT="${SHA_SHORT:-$(git rev-parse --short HEAD)}"
SIGNED_WITH_SECRET="${SIGNED_WITH_SECRET:-false}"

APK_NAME="$(basename "$APK_FILE")"
EXE_NAME="$(basename "$EXE_FILE")"

human_size() {
  local bytes
  bytes="$(stat -c%s "$1" 2>/dev/null || stat -f%z "$1")"
  awk -v b="$bytes" 'BEGIN {
    split("B KB MB GB", u, " ");
    i = 1;
    while (b >= 1024 && i < 4) { b /= 1024; i++ }
    printf (i == 1 ? "%d %s" : "%.1f %s"), b, u[i]
  }'
}

APK_SIZE="$(human_size "$APK_FILE")"
EXE_SIZE="$(human_size "$EXE_FILE")"
APK_SHA="$(sha256sum "$APK_FILE" | cut -d' ' -f1)"
EXE_SHA="$(sha256sum "$EXE_FILE" | cut -d' ' -f1)"

PREV_TAG="$(git describe --tags --abbrev=0 2>/dev/null || true)"
if [ -n "$PREV_TAG" ]; then
  RANGE="${PREV_TAG}..HEAD"
  CHANGELOG_HEADING="Changes since ${PREV_TAG}"
else
  RANGE="HEAD"
  CHANGELOG_HEADING="Changes in this build"
fi
CHANGELOG="$(git log --no-merges --pretty=format:'- %s (%h)' $RANGE 2>/dev/null | head -n 25 || true)"
if [ -z "$CHANGELOG" ]; then
  CHANGELOG="- Initial offline build"
fi

if [ "$SIGNED_WITH_SECRET" = "true" ]; then
  UPDATE_NOTE="This APK is signed with the project's permanent key, so a newer build installs straight over an older one."
else
  UPDATE_NOTE="**Update note:** this GitHub build was signed with an automatically generated key. If Android refuses to install a newer version over an older one, uninstall the old copy first (your data lives in the app, so export a backup from Settings before doing that). To make future updates install cleanly, add the four Android signing secrets described in BUILDING.md."
fi

cat <<EOF
# Rijal al-Fajr — ${TAG}

**رجال الفجر · Dawn Prayer Companion** — a Fajr tracker for you, your family, and your children.
This release ships two standalone builds that run **completely offline**: no internet, no account, no server.

Built from \`${SHA_SHORT}\` on ${BUILD_DATE}.

## Downloads

| Build | File | Size | Runs on |
| --- | --- | --- | --- |
| 📱 Android app | \`${APK_NAME}\` | ${APK_SIZE} | Android 8.0 (API 26) and newer |
| 🖥️ Windows desktop (portable) | \`${EXE_NAME}\` | ${EXE_SIZE} | Windows 10 / 11, 64-bit |

## Install on your phone (APK)

1. Tap **\`${APK_NAME}\`** above and download it on the phone.
2. Open the downloaded file (Downloads app, or your browser's download list).
3. If Android asks, allow the browser/file manager to **install unknown apps** for this one file.
4. Tap **Install**, then **Open**. The app launches in full screen with no address bar, no browser chrome and no network access.

Your Fajr check-ins, squad, kids' stars, adhkar and masjid list are stored locally on the phone (IndexedDB). They stay after reboots and app restarts. Use **Data Tools → Export JSON** to save a backup copy, and **Import JSON** to restore it or move to a new phone.

${UPDATE_NOTE}

## Run on Windows (portable EXE)

1. Download **\`${EXE_NAME}\`**.
2. Double-click it. Nothing is installed and no administrator rights are needed — it unpacks into a temporary folder and runs.
3. Windows SmartScreen may show "Windows protected your PC" the first time because the file is not code-signed: choose **More info → Run anyway**.
4. Press **F11** for true full screen, **Esc** to leave it.

Data is kept per Windows user, in the normal Electron app-data folder, and survives replacing the EXE with a newer build.

## Fully offline

Every dependency is bundled inside each build at compile time — stylesheet engine, charts, icons, confetti and all three font families (Amiri, Inter, Noto Nastaliq Urdu). Neither build makes a single network request, so both keep working in airplane mode, on a dead Wi-Fi network, or with no SIM card. Nothing is sent anywhere: there are no analytics, no accounts and no telemetry.

## ${CHANGELOG_HEADING}

${CHANGELOG}

## Build details

| | |
| --- | --- |
| Version | \`${VERSION}\` |
| Tag | \`${TAG}\` |
| Commit | \`${SHA_SHORT}\` |
| Built | ${BUILD_DATE} |
| APK variant | Universal, release-signed, full screen, portrait + landscape |
| EXE variant | Portable single file, x64, bundles its own browser engine |

## Verify your download

\`\`\`
${APK_SHA}  ${APK_NAME}
${EXE_SHA}  ${EXE_NAME}
\`\`\`

The same values are in \`SHA256SUMS.txt\`. Each build is produced automatically by GitHub Actions from this repository's source, so the artifacts always match the commit listed above.
EOF
