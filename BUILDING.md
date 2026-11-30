# Building the offline APK & portable EXE

Every push to `main` runs `.github/workflows/build-release.yml`. GitHub's own runners
bundle the web app, compile the Android app and the Windows desktop app, and publish
them as a new versioned GitHub Release. Nothing is built on your machine and nothing
large is stored locally.

## What gets built

| Target | How | Result | 
| ----- | ----- | ----- | 
| Android | WebView shell in `build/android` around `index.html` | `RijalAlFajr-<version>-universal.apk` (full screen, release-signed, offline) | 
| Windows | Electron shell in `build/electron` around `index.html` | `RijalAlFajr-<version>-portable.exe` (single file, no installer, offline) | 

Both builds embed a copy of the app with every CDN dependency and font downloaded
at build time by `build/web/build-web.mjs` into `dist/www` (including Tailwind CSS,
Chart.js, Lucide Icons, Canvas Confetti, and the `Inter`, `Amiri`, and
`Noto Nastaliq Urdu` fonts). That script fails the build if `index.html` still points
at a remote URL, so a release can never be accidentally online-only.

Nothing about the pipeline touches `index.html`: keep developing the app exactly
as before.

## Packaged App & Native Shell Integrations in `index.html`

`index.html` includes built-in runtime hooks so the exact same single-file web app
behaves like a native app inside both the Android APK and the Windows portable EXE:

* **Automatic Packaged-Mode Detection (`isInstalledOrPackaged()` / `data-packaged="true"`):**
  Detects standalone PWAs, Android WebView wrappers (`window.__RIJAL_PACKAGED__`,
  `android-app://`, `appassets.androidplatform.net`, `/android_asset/`, `AndroidBridge`,
  `WebToApp`, `Capacitor`, `Cordova`, `wv`), and Electron (`Electron/`,
  `process.type === 'renderer'`). When running inside a packaged build or installed PWA,
  all browser-only PWA install buttons (`.install-only`) are hidden automatically.

* **Android Hardware Back-Button Handler (`window.__rijalHandleBack()`):**
  The Android WebView shell can invoke `window.__rijalHandleBack()` on hardware Back
  presses. It returns `true` after closing the topmost open modal (Settings, Custom
  Prayer Timings, Day Log, Adhkar, Reminders, Member, Reward, Masjid, PWA, or Reset),
  keeps an actively ringing Fajr alarm protected until dismissed/snoozed, or navigates
  back to the `Today` tab before returning `false` to allow exiting the app.

* **Web Hosting (`manifest.json` & `sw.js` v3):**
  When hosted on HTTPS (e.g., GitHub Pages), `index.html` loads `./manifest.json` if
  present (falling back to a runtime Canvas-generated `192×192` / `512×512` PNG
  manifest) and registers `./sw.js` (`rijal-al-fajr-v3`, network-first with offline
  cache fallback). Both are bypassed cleanly in packaged offline builds.

* **Offline-First Storage & Mobile Sensors:**
  All 9 IndexedDB v2 stores (including custom prayer timings, 5 daily prayers, Morning &
  Evening Adhkar, custom Dhikr/reminders, and Fresh Start onboarding) persist locally
  with an automatic `localStorage` fallback. Device GPS, live Qibla orientation compass,
  Wake Lock, and Notifications degrade gracefully when a permission or sensor is
  unavailable.

* **Optional Online APIs & Offline Caching (`IndexedDB v3` — 12 Stores):**
  Runtime `fetch()` calls to free HTTPS APIs (Al Quran Cloud, fawazahmed0 Hadith API,
  AlAdhan Calendar & Asma ul-Husna, Open-Meteo Dawn Weather, OpenStreetMap Overpass,
  and rss2json Islamic RSS feeds) are strictly guarded by `navigator.onLine`, a 7-second
  `AbortController` timeout, and the **Settings → Enable Online Islamic APIs** toggle.
  All responses cache into `onlineCache` so the offline APK and portable EXE remain
  100% functional without internet access.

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

   ```
   keytool -genkeypair -v -keystore release.keystore -alias rijalalfajr \
     -keyalg RSA -keysize 2048 -validity 10950 \
     -storepass YOUR_PASSWORD -keypass YOUR_PASSWORD \
     -dname "CN=Rijal al-Fajr, O=Personal, C=PK"
   
   ```

2. Base64-encode it (macOS/Linux):

   ```
   base64 -w0 release.keystore > keystore.b64
   
   ```

   PowerShell: `[Convert]::ToBase64String([IO.File]::ReadAllBytes("release.keystore"))`

3. Add the secrets:

   | Secret | Value | 
   | ----- | ----- | 
   | `ANDROID_KEYSTORE_BASE64` | contents of `keystore.b64` | 
   | `ANDROID_KEYSTORE_PASSWORD` | the store password you chose | 
   | `ANDROID_KEY_ALIAS` | `rijalalfajr` | 
   | `ANDROID_KEY_PASSWORD` | the key password you chose | 

Keep a copy of the keystore somewhere safe: losing it means future builds can no
longer update installed copies.

## Running one build by hand

Actions tab → **Build & Release (offline APK + portable EXE)** → **Run workflow**.

## Local checks (optional, no build)

```
node build/web/build-web.mjs     # produces dist/www, the offline web bundle

```

Artifacts land in the release page, not in the repository: `dist/`, `build/electron/www`,
`build/android/app/build` and `build/electron/dist` are all gitignored.