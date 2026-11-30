# Building the offline APK & portable EXE

Every push to `main` runs `.github/workflows/build-release.yml`. GitHub's own runners
bundle the web app, compile the Android app and the Windows desktop app, and publish
them as a new versioned GitHub Release. Nothing is built on your machine and nothing
large is stored locally.

## What gets built

| Target | How | Result |
| --- | --- | --- |
| Android | WebView shell in `build/android` around `index.html` | `RijalAlFajr-<version>-universal.apk` (full screen, release-signed, offline) |
| Windows | Electron shell in `build/electron` around `index.html` | `RijalAlFajr-<version>-portable.exe` (single file, no installer, offline) |

Both builds embed a copy of the app with every CDN dependency and font downloaded
at build time by `build/web/build-web.mjs` into `dist/www`. That script fails the
build if `index.html` still points at a remote URL, so a release can never be
accidentally online-only.

Nothing about the pipeline touches `index.html`: keep developing the app exactly
as before.

## Versioning

* Base version lives in `version.txt` (currently `1.0`).
* Each CI run appends the workflow run number as the patch: `1.0.57`.
* The release tag is the same value with a `v`: `v1.0.57`.
* Bump `version.txt` to `1.1` (or `2.0`) when you want a new minor/major line.

## Releases

Each release includes:

* the APK and the portable EXE,
* a `SHA256SUMS.txt` checksum file,
* a generated description with download sizes, install steps, the offline guarantee,
  the changelog since the previous tag, and checksums (`build/ci/release-notes.sh`).

## Optional: permanent Android signing key (recommended)

Without a key, CI signs each APK with a temporary one. The APK installs fine, but a
later build cannot be installed over it — Android rejects a different signature.
Add these repository secrets (**Settings → Secrets and variables → Actions**) once
and every future update installs straight over the old app:

1. Create a keystore once (locally, then delete it from your machine if you like):

   ```bash
   keytool -genkeypair -v -keystore release.keystore -alias rijalalfajr \
     -keyalg RSA -keysize 2048 -validity 10950 \
     -storepass YOUR_PASSWORD -keypass YOUR_PASSWORD \
     -dname "CN=Rijal al-Fajr, O=Personal, C=PK"
   ```

2. Base64-encode it (macOS/Linux):

   ```bash
   base64 -w0 release.keystore > keystore.b64
   ```

   PowerShell: `[Convert]::ToBase64String([IO.File]::ReadAllBytes("release.keystore"))`

3. Add the secrets:

   | Secret | Value |
   | --- | --- |
   | `ANDROID_KEYSTORE_BASE64` | contents of `keystore.b64` |
   | `ANDROID_KEYSTORE_PASSWORD` | the store password you chose |
   | `ANDROID_KEY_ALIAS` | `rijalalfajr` |
   | `ANDROID_KEY_PASSWORD` | the key password you chose |

Keep a copy of the keystore somewhere safe: losing it means future builds can no
longer update installed copies.

## Running one build by hand

Actions tab → **Build & Release (offline APK + portable EXE)** → **Run workflow**.

## Local checks (optional, no build)

```bash
node build/web/build-web.mjs     # produces dist/www, the offline web bundle
```

Artifacts land in the release page, not in the repository: `dist/`, `build/electron/www`,
`build/android/app/build` and `build/electron/dist` are all gitignored.
