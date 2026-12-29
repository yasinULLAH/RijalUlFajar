# 🕌 Rijal al-Fajr (رجال الفجر) — Dawn Prayer Community PWA

<div align="center">

**A Single-File, Offline-First, Mobile-First Progressive Web App (PWA) for Waking Up Together for Fajr Prayer**

**دوستوں، اہلِ خانہ اور بچوں کے ساتھ باجماعت فجر کی نماز کے لیے ایک مکمل آف لائن موبائل ایپ**

</div>

## 📖 Table of Contents / فہرستِ مضامین

1. [Overview & Inspiration / تعارف اور پس منظر](#1-overview--inspiration--تعارف-اور-پس-منظر)

2. [Screenshots & Visual Tour / ایپ کے اسکرین شاٹس](#2-screenshots--visual-tour--ایپ-کے-اسکرین-شاٹس)

3. [Architecture & Technical Stack / سافٹ ویئر ڈھانچہ](#3-architecture--technical-stack--سافٹ-ویئر-ڈھانچہ)

4. [Complete Module-by-Module Guide / تمام ماڈیولز کی مکمل تفصیل](#4-complete-module-by-module-guide--تمام-ماڈیولز-کی-مکمل-تفصیل)

5. [Cross-Module Data Flow & Ripple Effects / تمام حصوں کا باہمی ربط](#5-cross-module-data-flow--ripple-effects--تمام-حصوں-کا-باہمی-ربط)

6. [IndexedDB v3 (upgraded from v2) Schema / آف لائن ڈیٹابیس کا ڈھانچہ](#6-indexeddb-v2-schema--آف-لائن-ڈیٹابیس-کا-ڈھانچہ)

7. [PWA Installation & Hosting Guide / ایپ انسٹال اور ہوسٹ کرنے کا طریقہ](#7-pwa-installation--hosting-guide--ایپ-انسٹال-اور-ہوسٹ-کرنے-کا-طریقہ)

8. [Backup, Restore, Sample Data & Fresh Start / بیک اپ، ری اسٹور، ڈیمو اور نیا آغاز](#8-backup-restore-sample-data--fresh-start--بیک-اپ-ری-اسٹور-ڈیمو-اور-نیا-آغاز)

9. [Credits & Support / تیاری اور رابطہ](#9-credits--support--تیاری-اور-رابطہ)

## 1. Overview & Inspiration / تعارف اور پس منظر

### 🇬🇧 English

**Rijal al-Fajr (رجال الفجر)** is a production-ready, mobile-first Progressive Web App inspired by the viral Islamic dawn prayer movement that originated at **Masjid Abi Bakr al-Siddiq** in **Bordj Bou Arréridj, eastern Algeria**, initiated by Quran teacher **Omar Aissaoui** with a small circle of children and later spreading worldwide (*Nashama al-Fajr* in Jordan, *Fursan al-Fajr* in Morocco, *Rijalat al-Fajr* in Egypt, and beyond).

Designed with a **React Native-like mobile interface** (frosted-glass top header, 5-tab bottom navigation bar on mobile, adaptive side rail on desktop, tactile press feedback, bottom-sheet modals with drag handles, safe-area insets, and toast alerts), the entire application runs from a **single self-contained HTML file** (`index.html`, originally `rijal-al-fajr.html`) backed by **IndexedDB v2** for 100% private, offline-first persistence — and also packages cleanly into standalone **offline Android APK** and **Windows portable EXE** builds.

### 🇵🇰 اردو

**رجال الفجر (Rijal al-Fajr)** ایک جدید، تیز رفتار اور مکمل طور پر آف لائن چلنے والی موبائل فرسٹ ایپ ہے جو الجزائر کے صوبے برج بوعریریج کی مسجدِ ابی بکر صدیق سے شروع ہونے والی عالمی فجر تحریک سے متاثر ہو کر بنائی گئی ہے۔ اس کا مقصد مسلمانوں، دوستوں، والدین اور بچوں کو فجر کی نماز باجماعت ادا کرنے، پانچوں نمازوں کی پابندی، رات کو جلدی سونے، صبح و شام کے اذکار، تلاوتِ قرآن اور چالیس دن تکبیرِ اولیٰ کے چیلنج پر کاربند رکھنا ہے۔ پوری ایپ ایک ہی فائل (`index.html` / `rijal-al-fajr.html`) پر مشتمل ہے اور آپ کا تمام ڈیٹا آپ کے اپنے موبائل یا کمپیوٹر میں محفوظ رہتا ہے۔

## 2. Screenshots & Visual Tour / ایپ کے اسکرین شاٹس

> Explore the live **Rijal al-Fajr (رجال الفجر)** interface across all 5 core modules — from the astronomical Dawn Countdown, Custom Prayer Timings, 5 Daily Prayers Tracker, and 40-Day Takbir al-Ula Challenge to the Wake Squad, Kids Fajr Heroes Certificates, Full Morning & Evening Arabic Adhkar, Live Qibla Compass, Reflection Journal, and 14d/30d Analytics Insights.
>
> **رجال الفجر** کے تمام بنیادی حصوں — فجر کا لائیو کاؤنٹ ڈاؤن، اوقاتِ نماز میں ذاتی ترمیم، پانچوں نمازوں کا ٹریکر، 40 دن کا تکبیرِ اولیٰ چیلنج، فجر اسکواڈ، بچوں کے فجر ہیروز سرٹیفکیٹ، صبح و شام کے مکمل مسنون اذکار، لائیو قبلہ کمپاس، فجر ڈائری اور 14/30 دن کی تفصیلی رپورٹس کا بصری تعارف۔

<table>
<tr>
<td width="50%" align="center" valign="top">
<strong>1. Dawn Countdown &amp; Today's Fajr Check-In</strong><br/>
<sub>Live Countdown • 7-Slot Prayer Strip • Check-In Modes &amp; Quran Stepper</sub><br/><br/>
<a href="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_45_AM.png">
<img src="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_45_AM.png" alt="Rijal al-Fajr — Today Dashboard Hero Countdown, Prayer Strip, and Fajr Check-In" width="100%"/>
</a>
</td>
<td width="50%" align="center" valign="top">
<strong>2. 40-Day Takbir al-Ula Challenge &amp; Hadith</strong><br/>
<sub>Quick Action Cards • 40-Day Visual Matrix • Prophetic Motivation</sub><br/><br/>
<a href="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_46_AM.png">
<img src="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_46_AM.png" alt="Rijal al-Fajr — Quick Actions, 40-Day Takbir al-Ula Challenge Grid, and Prophetic Motivation" width="100%"/>
</a>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<strong>3. Fajr Circle &amp; Wake Squad Roll Call</strong><br/>
<sub>Squad KPIs • Dawn Walk Meetup • Member Status &amp; WhatsApp Broadcast</sub><br/><br/>
<a href="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_47_AM.png">
<img src="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_47_AM.png" alt="Rijal al-Fajr — Fajr Circle Wake Squad, Dawn Walk Plan, and WhatsApp Broadcast" width="100%"/>
</a>
</td>
<td width="50%" align="center" valign="top">
<strong>4. Kids Fajr Heroes &amp; Dawn Certificate</strong><br/>
<sub>Star Bank • Rewards Shop • Quran Halqa Log • 900×580 Canvas Certificate</sub><br/><br/>
<a href="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_47_AM2.png">
<img src="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_47_AM2.png" alt="Rijal al-Fajr — Kids Fajr Heroes Star Bank, Rewards Shop, Halqa Log, and Canvas Certificate" width="100%"/>
</a>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<strong>5. Ibadah &amp; Alarm Studio — Morning &amp; Evening Adhkar</strong><br/>
<sub>Adhkar • Tasbih • Sleep • Alarm • Full Authentic Arabic Texts</sub><br/><br/>
<a href="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_47_AM3.png">
<img src="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_47_AM3.png" alt="Rijal al-Fajr — Ibadah Studio with Morning and Evening Adhkar Cards" width="100%"/>
</a>
</td>
<td width="50%" align="center" valign="top">
<strong>6. Masjid Hub, Qibla Finder &amp; Analytics</strong><br/>
<sub>14d/30d Consistency Chart • Share Streak PNG • Live Qibla • Local Masajid</sub><br/><br/>
<a href="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_48_AM4.png">
<img src="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_48_AM4.png" alt="Rijal al-Fajr — Masjid Hub, Qibla Direction Compass, Analytics Graph, and Backup Tools" width="100%"/>
</a>
</td>
</tr>
</table>

| \# | Screen / View | Key Highlights Shown in Screenshot | 
| ----- | ----- | ----- | 
| **1** | **Today Dashboard (Upper)** | Astronomical countdown to Fajr, Tahajjud (last third) time, active next-prayer highlight, `Edit Timings` button, 7-slot prayer bar, 4 prayer modes, spiritual boosters, Post-Fajr Quran stepper (`-1`/`+1`/`+5` + goal), 5 Daily Prayers tracker, and companion chips. | 
| **2** | **Today Dashboard (Lower)** | Daily reflection input, 4 Quick Action jump cards, interactive 40-Day Takbir al-Ula Challenge grid with milestone badges & Day Log Edit modal, and Prophetic Fajr Hadith card with Custom Reminders manager. | 
| **3** | **Fajr Circle & Wake Squad** | Live roll-call KPIs, Dawn Walk meetup time/location, role filters, member status cards (with Call/SMS/WhatsApp nudges & auto-credit `✓ Today`), Copy Roll Call, and 1-tap WhatsApp wake-up broadcast. | 
| **4** | **Kids Fajr Heroes (`أبطال الفجر`)** | Child profile switcher, Star Bank (`-1` / `+1`), Rewards Shop with redemption history, Post-Fajr Quran Halqa tracker (child + lesson type), and live downloadable `900×580` Certificate with 3 award templates. | 
| **5** | **Ibadah & Alarm Studio** | Segmented `Adhkar / Tasbih / Sleep / Alarm` navigation, Morning (8) & Evening (6) Adhkar filter + Custom Dhikr CRUD, circular-ring Tasbih with custom dhikr & undo, Sleep countdown & dua, and Auto-Track Fajr Alarm with volume & notifications. | 
| **6** | **Masjid & Stats (Insights)** | 4 KPIs, 14-day/30-day Chart.js consistency graph with Share Streak PNG, tappable Reflection Journal, Live Qibla Compass (`255° from North`, `3,289 km`), Local Masjid Hub (all 5 prayers + Jumu'ah), Movement Story, and JSON/PWA tools. | 

> 💡 **Try it now:** Launch the live web app at [**GitHub Pages**](https://www.google.com/search?q=https%3A%2F%2Fyasinullah.github.io%2FRijalUlFajar%2F) or download the offline **Android APK** & **Windows EXE** builds from [**Latest Releases**](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FyasinULLAH%2FRijalUlFajar%2Freleases%2Flatest).

## 3. Architecture & Technical Stack / سافٹ ویئر ڈھانچہ

* **Single-File Portable Core:** `index.html` (formerly `rijal-al-fajr.html`) — HTML5 + CSS3 Custom Properties + Vanilla ES6+ JavaScript.

* **UI & Visual Libraries:** Tailwind CSS v3.4.17, Lucide Icons v0.460.0, Chart.js v4.4.1, Canvas Confetti v1.9.3, Google Fonts (`Inter`, `Amiri`, `Noto Nastaliq Urdu`).

* **Offline Storage:** Native **IndexedDB v2** (`RijalAlFajrDB`) with 9 object stores and an automatic `localStorage` fallback (`rijal_fajr_fallback_v2`) for restricted environments.

* **PWA & Native Wrapper Capabilities:**

  * Checks for `./manifest.json` on HTTP/HTTPS and falls back to runtime canvas-rendered `192×192` & `512×512` PNG app icons embedded into a dynamic Web App Manifest (`data:application/manifest+json`).

  * `apple-mobile-web-app-capable`, `beforeinstallprompt` 1-tap native install, online/offline indicator dot, and a downloadable companion `sw.js` Service Worker (v3, `rijal-al-fajr-v3`, network-first with cache fallback) for HTTPS hosting.

  * **Packaged App Auto-Detection (`isInstalledOrPackaged` / `data-packaged="true"`):** Automatically detects standalone PWA, Android APK WebView wrappers (`__RIJAL_PACKAGED__`, `android-app://`, `appassets.androidplatform.net`, `WebToApp`, `Capacitor`, `Cordova`, `wv`), and Windows Electron EXE — cleanly hiding browser-only PWA install triggers when running inside packaged builds.

  * **Native Android Back-Button Hook (`window.__rijalHandleBack`):** Gracefully closes open modals first, protects active ringing alarms, and returns to the Today tab before exiting.

  * **Automatic Midnight Rollover:** Detects date change at midnight without page reload and refreshes daily roll-call, Adhkar, Tasbih, and check-in states automatically.

* **Themes (3 Switchable Palettes):**

  * **Daylight (Default):** Crisp light-first high-contrast emerald & gold palette.

  * **Fajr Pre-Dawn Dark:** Low-glare twilight navy theme engineered for 4:30 AM use.

  * **Emerald Classic:** Soft sage-tinted daylight aesthetic.

* **Languages (3 Live Locales):** English (`LTR`), اردو (`RTL`), and العربية (`RTL`) with instant 1-tap switching, full modal/control translation coverage, and automatic Hijri + Gregorian date display.

## 4. Complete Module-by-Module Guide / تمام ماڈیولز کی مکمل تفصیل

### Tab 1: 🌅 Today (`آج کا فجر`)

1. **Live Dawn Countdown, Tahajjud & 7-Slot Prayer Times Hero Card:**

   * Calculates accurate astronomical times for **Fajr, Fajr Jama'at, Sunrise, Dhuhr, Asr, Maghrib, and Isha** plus **Tahajjud (Last Third of the Night)** using NOAA/PrayTimes solar angle equations.

   * Highlights the **upcoming prayer slot** in gold on the horizontal-scroll/grid 7-slot strip and displays a live sub-countdown (`Next: <Prayer> <Time> (Xh Ym)`).

   * Supports **5 Calculation Methods** (Karachi 18°/18°, Muslim World League, Umm al-Qura, ISNA, Egyptian) and **Asr Juristic Method** (Hanafi 2× shadow or Standard 1× shadow).

   * Supports **12 City Presets** (Bannu, Islamabad, Lahore, Karachi, Bordj Bou Arréridj, Amman, Makkah, Madinah, Cairo, Istanbul, London, New York), custom city label, manual coordinates + **UTC timezone offset**, or **Device GPS Detection**.

   * **Primary Masjid Iqamah Sync:** Option in Settings (or directly on the Primary Masjid card) to override auto-calculated times with your Primary Masjid's exact prayer timings.

   * **Custom Prayer Timings Editor (`Edit Timings`):** Set exact custom times (`HH:MM`) or `±` minute adjustments (`-120` to `+120` min) for any of the 7 prayer slots, 1-tap **Load Primary Masjid**, or **Reset to Auto**.

   * Displays a live second-by-second countdown to the next Fajr Jama'at alongside your **Current Streak** and **Best Streak**.

2. **One-Tap Daily Fajr Check-In & 5 Daily Prayers Tracker:**

   * Choose prayer mode: **Masjid Jama'at**, **Masjid (Solo)**, **Family Jama'at**, or **Prayed at Home**.

   * Toggle 4 spiritual boosters: **Takbir al-Ula (تکبیرِ اولیٰ)**, **2 Sunnah Fajr**, **Morning Adhkar**, and **Ishraq / Duha**.

   * Log **Post-Fajr Quran Pages** with `-1`, editable numeric input (`0–604`), `+1`, and quick **`+5`** buttons, tracked against your configurable **Daily Quran Goal**.

   * Select **Companions** (friends, family, children) who prayed with you today, plus an optional **Daily Reflection / Dua Note**.

   * **5 Daily Prayers Tracker:** Track all 5 daily prayers (**Fajr, Dhuhr, Asr, Maghrib, Isha**) directly in Today's card (`X / 5` counter) by tapping each slot to cycle `○` → `🕌 Masjid` → `🏠 Home`.

   * Saving triggers a celebratory Web Audio chime + confetti and persists to IndexedDB; **Clear Log** safely removes today's entry and reverts credited companion stats.

3. **Quick Action Shortcuts Strip:**

   * Instant jumps to **Wake Squad** (shows how many are awake/at masjid), **Sleep Early** (shows tonight's target bedtime), **Adhkar & Tasbih** (shows daily Morning Adhkar progress & dhikr count), and **Qibla Finder** (shows exact bearing degrees from North).

4. **40-Day Takbir al-Ula Challenge Grid:**

   * Interactive 40-day visual matrix (color-coded for Masjid vs. Home, with ⭐ for Takbir al-Ula and a gold ring on Today) plus live summary badges (`🕌 Masjid count`, `⭐ Takbir Ula count`, and dynamic milestone badges: *10+ Days Habit*, *Halfway Milestone*, *30+ Days Strong*, *40-Day Champion!*).

   * Tap any past or present cell to open the **Day Log Edit Modal** — edit prayer mode, all 4 boosters, Quran pages, reflection note, or remove the log cleanly; tap **Restart 40-Day Window** to begin a fresh 40-day cycle.

5. **Prophetic Motivation Card & Custom Reminders Manager:**

   * 5 authentic Fajr Hadiths from *Sahih Muslim*, *Sunan Abi Dawud*, and *Jami' at-Tirmidhi* in English, Urdu, and Arabic with a **Next Reminder** cycler.

   * **Add / Edit Reminders:** Add, edit, and delete your own custom Ayahs, Hadiths, Duas, or personal Fajr intentions to cycle alongside the built-in reminders.

### Tab 2: 👥 Fajr Circle & Wake Squad (`رفقائے فجر`)

1. **Roll Call KPI Strip:** Live counts of **Squad Size**, **Awake Today**, and **At Masjid 🕌**.

2. **Dawn Walk & Meetup Planner:** Set a neighborhood meeting point (e.g., *Main Gate / Street Corner*) and departure time. Automatically included inside your WhatsApp wake-up broadcast.

3. **Member Management (Full CRUD):** Add, **Edit**, or Delete companions with Name, Role (`Friend`, `Child`, `Family`, `Imam / Teacher`), optional Age, WhatsApp phone number, and Avatar.

4. **Live Morning Roll Call, Auto-Credit & Filtering:** Filter by role; tap any member's status pill to cycle `Sleeping 😴` → `Awake ☀️` → `At Masjid 🕌`. Reaching `At Masjid 🕌` automatically credits `+1 Fajr`, `+1 Streak`, and `+1 Star` (for children) once per day with a `✓ Today` badge (duplicate-safe).

5. **Direct Call, SMS, 1-Tap WhatsApp Nudge, Copy Roll Call & Group Broadcast:** Call (`tel:`) or SMS (`sms:`) members with saved numbers directly, send a personalized WhatsApp wake-up nudge (or copy to clipboard if no phone is saved), **Copy Roll Call** attendance summary, or broadcast a ready-made group message with your Primary Masjid name, Jama'at time, and Dawn Walk meetup spot.

### Tab 3: ✨ Kids Heroes Hub (`أبطال الفجر`)

1. **Child Selector & Star Bank:** Switch between children in your circle; view each child's **Star Bank**, streak, total Fajrs, and rank progression:

   * 🌟 *Fajr Spark (1–6 Stars)* → 🌅 *Dawn Walker (7–19 Stars)* → 🛡️ *Masjid Knight (20–39 Stars)* → 👑 *40-Day Fajr Hero (40+ Stars)*.

2. **Instant Star Awarding & Undo:** Award `+1 Star ⭐` directly with chime + confetti celebration, or tap `-1` to undo an accidental star award safely.

3. **Fajr Star Rewards Shop & Redemption History:** Create custom family/masjid rewards (e.g., *Ice Cream Treat*, *Storybook*, *Bicycle*) with star costs; redeem stars when unlocked, track claim counts, and view **Recent Claims** history (child name, reward, and date).

4. **Post-Fajr Quran Halqa Log:** Record daily Surahs/lessons by **Child** (or All Halqa / Circle) and **Lesson Type** (`Memorized 🌟`, `Reviewed 🔁`, `Recited 📖`), with a **Show All / Show Less** toggle for longer logs (inspired by Ustadh Omar Aissaoui's Masjid Abi Bakr al-Siddiq circle).

5. **Printable Fajr Hero Certificate Generator (3 Award Templates):** Choose between **Dawn Hero Award**, **40-Day Takbir Champion**, and **Quran Halqa Star** to dynamically render a high-resolution `900×580` HTML5 Canvas certificate featuring Arabic & English calligraphy, child's name, star count, streak, primary masjid, and date — downloadable as a **PNG** for printing or WhatsApp sharing.

### Tab 4: 📿 Ibadah & Alarm (`عبادت و الارم`)

1. **Morning & Evening Adhkar (`أذكار الصباح والمساء`) + Custom Dhikr CRUD:**

   * Switch between **☀️ Morning Adhkar (8 authentic Adhkar)** — full Ayat al-Kursi, 3 Quls, full Sayyid al-Istighfar, Morning Gratitude, Bismillah protection, Contentment with Allah (`رضيت بالله رباً` ×3), Sufficiency in Allah (`حسبي الله` ×7), and SubhanAllahi wa bihamdihi — and **🌙 Evening Adhkar (6 authentic Adhkar)** including Evening Gratitude and Refuge in Perfect Words (`أعوذ بكلمات الله التامات` ×3).

   * Full Arabic text with English, Urdu, and Arabic notes, interactive tap-to-count buttons, completion progress bar, and reset button. Completing all Morning Adhkar auto-checks the Adhkar booster on Today's Check-In.

   * **+ Add Dhikr:** Add, Edit, and Delete your own custom Morning or Evening Adhkar with Arabic text, target count (`1–1000`), title, and meaning/note.

2. **Tactile Digital Tasbih Counter:**

   * Large thumb-friendly orb surrounded by an animated **circular SVG progress ring** and live **Round Counter** (`Round 1`, `Round 2`...).

   * 6 Sunnah presets (SubhanAllah 33, Alhamdulillah 33, Allahu Akbar 34, Astaghfirullah 100, Durood 100, La ilaha illallah 100) plus a **Custom Dhikr / Target** mode (`1–10,000`).

   * **`-1` Undo** button, independent **Sound** and **Vibration (Haptic)** checkboxes, celebration on target completion, and persistent **Session Count**, **Today's Total**, and **Lifetime Dhikr** counters.

3. **Sunnah Early Sleep Calculator & Screen-Off Guard:**

   * Adjust your sleep goal slider (`6.0` to `9.0` hrs) to auto-calculate your ideal **Bedtime**, **Phone Screen-Off Time**, and live **Bedtime Countdown** based on tomorrow's Fajr Adhan.

   * Displays the **Sunnah Sleep Dua** (`بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا`) with translation.

   * Log tonight's bedtime, screen-off time, and 4-item **Sunnah Before Sleep** checklist (*Wudu, Ayat al-Kursi, Phone away from bed, Sincere Fajr Niyyah*) with full checkbox restoration and a 7-day history list.

4. **Fajr Dawn Chime Alarm Studio:**

   * Synthesized Web Audio alarm (reusing a single leak-free `AudioContext`) with 3 melodies (*Peaceful Dawn Chime*, *Melodic Fajr Call*, *Energetic Wake Bell*) and a **Volume Slider** (`20%–100%`).

   * **Sync 20m before Fajr** 1-tap button + **Auto-Track 20m Before Fajr Daily** toggle (automatically adjusts wake time as Fajr shifts seasonally).

   * **Preview**, **Test Dismiss**, **Screen Wake Lock** toggle (with automatic recovery on tab visibility), **Alerts (Browser Notifications)** toggle, and an interactive ringing modal requiring **3 taps of the Waking-Up Dhikr** to dismiss (plus a **5-Minute Snooze** option).

### Tab 5: 📊 Masjid, Qibla & Insights (`مسجد و رپورٹ`)

1. **Analytics KPIs & 14-Day / 30-Day Chart.js Graph:** Tracks **Total Fajrs**, **Masjid Rate %**, **Takbir al-Ula %**, and **Total Quran Pages**, plotted as a dual-axis Bar + Line chart with a **14d / 30d** range switcher.

2. **Shareable Streak PNG Card:** Generates and downloads an `800×450` social status image showcasing your Fajr streak, total Fajrs, best streak, and city.

3. **Fajr Reflection Journal & History:** Reviews your 12 most recent Fajr logs (date, prayer mode, Takbir badge, Quran pages, reflection/Dua quote, and companions) — tap any entry to edit it directly.

4. **Static & Live Qibla Direction Compass:** Calculates exact spherical-trigonometry bearing to the Holy Kaaba (`21.4225°N, 39.8262°E`) and Haversine distance in kilometers, plus an **Enable Live Compass** mode using device orientation sensors (with iOS permission support) for real-time needle & dial rotation.

5. **Local Masjid Directory (Full CRUD + Full Prayer Timings):** Add, **Edit**, Delete, **Set Primary**, and 1-tap **Sync to Home** for local mosques with **Fajr Adhan/Iqamah, Dhuhr, Asr, Maghrib, Isha, and Jumu'ah** timings, Kids Circle badge, and Post-Fajr activities.

6. **Verified Movement Story & 5-Step Local Launch Blueprint:** Concise factual background of *Rijal al-Fajr* plus a practical 5-step guide to start a Fajr circle in your own neighborhood masjid.

7. **PWA Install Center & Data Management:** One-click PWA install / platform guide (auto-hidden inside packaged APK/EXE/installed PWA), downloadable `sw.js` (v3), **Load 14-Day Demo**, **Export JSON**, **Import JSON**, and confirmation-guarded **Reset All Data**.

## 5. Cross-Module Data Flow & Ripple Effects / تمام حصوں کا باہمی ربط

| Action Performed | Immediate Effects Across the App | 
| ----- | ----- | 
| **Log / Update / Clear Today's Fajr with Companions** | Updates `checkins` store → recalculates Hero Streak & Best Streak → updates 40-Day Grid & milestone badges → reconciles added/removed companions in `circle` (auto-adjusting their Fajr count, streak, Masjid status, and **Kids Star Bank**) → updates 14d/30d Chart, Reflection Journal & KPIs. | 
| **Change City / Coordinates / UTC Offset / Calculation Method / Asr Method / Custom Timings** | Updates `profile` → recalculates all 7 prayer times & Tahajjud time → updates live countdown & active prayer highlight → recalculates **Qibla Bearing & Distance** → updates **Recommended Bedtime, Screen-Off & Bedtime Countdown** → syncs Alarm timezone & Auto-Track wake time. | 
| **Set Primary Masjid + Enable Masjid Iqamah Sync (or Import Masjid Timings)** | Updates Hero Jama'at & prayer strip times + source badge → updates **WhatsApp Broadcast** mosque name & time → updates **Kids Certificate** mosque name → updates Desktop sidebar mosque preview. | 
| **Cycle Squad Member to `At Masjid 🕌`** | Auto-credits `+1 Fajr`, `+1 Streak`, and `+1 Star` (for kids) once per day (`✓ Today` badge) → updates Roll Call KPIs, Kids Star Bank, and Certificate. | 
| **Award/Undo Star or Redeem Kid Reward** | Updates child's `stars` in `circle` and `claimedCount` + `claims` history in `kidsRewards` → updates child's rank progress bar → redraws **Fajr Hero Certificate** live. | 
| **Complete Morning Adhkar or Tap Digital Tasbih** | Persists to `adhkarProgress` / `tasbihLogs` & `profile.lifetimeTasbih` → auto-checks Today's Adhkar booster when Morning Adhkar finishes → updates Today's Quick Action badge in real time. | 

## 6. IndexedDB v2 Schema / آف لائن ڈیٹابیس کا ڈھانچہ

Database Name: **`RijalAlFajrDB`** (Version `2`)

| Object Store | Key Path | Stored Records | 
| ----- | ----- | ----- | 
| `profile` | `id` (`"main"`) | User name, `quranGoal`, city/lat/lng/tz, calc & Asr methods, Jama'at offset, Masjid Iqamah toggle, `prayerOverrides`, `prayerOffsets`, theme, language, challenge start date, sleep goal, alarm settings (`alarmAutoSync`, `alarmVolume`, `notificationsEnabled`), meetup plan, `lifetimeTasbih`, `tasbihSessionCount`, `tasbihPreset`, `tasbihSound`, `tasbihHaptic`, `customAdhkar`, `customHadiths`, `freshStart`. | 
| `checkins` | `date` (`YYYY-MM-DD`) | Daily Fajr status, prayer mode, Takbir al-Ula, 2 Sunnah, Adhkar, Ishraq/Duha, Quran pages, companion IDs, reflection note, `dailyPrayers` (`dhuhr`, `asr`, `maghrib`, `isha`), timestamp. | 
| `circle` | `id` (auto) | Squad members (friends, children, family, imam), age, phone, avatar, streak, total Fajrs, child stars, daily roll-call status, `lastStatusDate`, `lastCreditedDate`. | 
| `kidsRewards` | `id` (auto) | Custom reward titles, star costs, icons, claim counts, `claims` redemption history (`childId`, `childName`, `date`). | 
| `sleepLogs` | `date` (`YYYY-MM-DD`) | Bedtime, screen-off time, Sunnah pre-sleep checklist count, `checks` array. | 
| `mosques` | `id` (auto) | Masjid name, area, Fajr Adhan & Iqamah, `dhuhrTime`, `asrTime`, `maghribTime`, `ishaTime`, `jumuahTime`, post-Fajr activities, Kids Circle flag, Primary flag. | 
| `adhkarProgress` | `date` (`YYYY-MM-DD`) | Separate `morning` and `evening` per-dhikr tap counts (with legacy `counts` compatibility). | 
| `tasbihLogs` | `date` (`YYYY-MM-DD`) | Daily total Digital Tasbih dhikr count. | 
| `halqaSessions` | `id` (auto) | Post-Fajr Kids Quran Halqa `surah`, `childId`, `lessonType` (`memorized` / `reviewed` / `recited`), `date`, and `timestamp`. | 

## 7. PWA Installation & Hosting Guide / ایپ انسٹال اور ہوسٹ کرنے کا طریقہ

1. **Instant Local Use:** Double-click `index.html` (or `rijal-al-fajr.html`) in any modern browser (Chrome, Edge, Safari, Firefox). All data persists locally in IndexedDB.

2. **Full Installable PWA (HTTPS Hosting):**

   * Upload `index.html` and `sw.js` (and optional `manifest.json`) together to any free HTTPS host (**GitHub Pages**, **Netlify**, **Vercel**, or **Cloudflare Pages**).

   * Open the HTTPS link on **Android Chrome** or **Desktop Chrome/Edge** and tap the **Install** button in the top bar (or sidebar) for 1-tap native app installation.

   * On **iPhone / iPad Safari**, tap **Share → Add to Home Screen → Add**.

3. **Offline Native Builds (Android APK & Windows Portable EXE):**

   * Download pre-built offline packages from GitHub Releases or build automatically via GitHub Actions — see [BUILDING.md](https://www.google.com/search?q=BUILDING.md) for full details.

## 8. Backup, Restore, Sample Data & Fresh Start / بیک اپ، ری اسٹور، ڈیمو اور نیا آغاز

* **Load 14-Day Demo / Load Sample Data:** Available under **Masjid & Stats → Data, Backup & Offline Storage** AND inside **Settings → Sample Data & Fresh Start**. Populates realistic 14-day Fajr check-ins, 5 daily prayers, starter squad members, kids rewards, sleep logs, and Quran Halqa entries so you can preview the entire app immediately.

* **Clean Sample & Start Fresh (Settings):** Wipes all sample/existing records with inline confirmation, sets `freshStart: true` (so starter demo records will not re-seed on reload), and focuses the **Your Name** field so you can enter your own details right away.

* **Export JSON:** Downloads a complete timestamped backup (`rijal-al-fajr-backup-YYYY-MM-DD.json`) of all 9 IndexedDB stores.

* **Import JSON:** Validates and restores any exported backup cleanly across devices (preserving `freshStart` state).

* **Reset All Data:** Guarded by a confirmation modal; wipes IndexedDB cleanly so you can start fresh.

## 8.5 Online-Enhanced (IndexedDB-Cached) & v3 Expansion Modules / آن لائن اور نئے آف لائن ماڈیولز

All new online integrations follow an **Online-Enhanced, IndexedDB-Cached** architecture (`onlineCache` store in **IndexedDB v3**, 12 stores total) with a master toggle in **Settings → Enable Online Islamic APIs, Weather & RSS**:

* **📖 Post-Fajr Quran Reader & Live Quran Radio (Tab 4 → `📖 Quran`):** Read and listen to **Ayah of the Day** or key Surahs (*Al-Fatihah, Ya-Sin, Al-Kahf, Ar-Rahman, Al-Waqiah, Al-Mulk, Al-Fajr, Al-Ikhlas*, etc.) in Arabic + English/Urdu via [Al Quran Cloud API](https://alquran.cloud/api) & [Audio CDN](https://alquran.cloud/cdn) (cached offline after first load), plus a 24/7 **Live Post-Fajr Quran Radio** player and 1-tap `+2 Pages to Today's Fajr`.
* **📡 Islamic Podcasts & Custom RSS Reader (Tab 4 → `📡 Feeds & Qada`):** Fetches curated feeds (**Yaqeen Podcast**, **Mufti Menk — Muslim Central**, **Omar Suleiman — Muslim Central**) via [rss2json](https://rss2json.com/docs) with in-app HTML5 audio playback, offline caching, and a **+ Custom RSS** form for any Masjid blog or Islamic podcast feed.
* **✨ Asma ul-Husna (99 Names of Allah):** Daily name reflection & browsable grid synced via [AlAdhan API](https://aladhan.com/prayer-times-api) with built-in offline backup.
* **📋 Qada (Missed Prayer) Catch-Up Tracker:** 100% offline tracker for missed **Fajr, Dhuhr, Asr, Maghrib, and Isha** prayers with `-1 ✓` / `+1` controls and a Quick Add Months calculator.
* **🌙 Ramadan & Sunnah Fasting Companion (Tab 1):** Auto-displays **Suhoor Ends (Fajr)**, **Iftar (Maghrib)**, live fasting countdown, automatic **Ramadan / Monday–Thursday / Ayyam al-Beed (13th–15th)** hints, and 1-tap **Fasting / Suhoor / Taraweeh** toggles (`fastingLogs` store).
* **🌐 Fresh Online Hadith (Tab 1):** Fetches authentic Sahih Muslim Hadiths in English, Urdu, or Arabic via [fawazahmed0 Hadith API](https://github.com/fawazahmed0/hadith-api) and caches them locally.
* **🌤️ Dawn Walk Weather Advisory (Tabs 1 & 2):** Shows Fajr-hour temperature & rain/jacket advisory via [Open-Meteo Weather API](https://open-meteo.com/en/docs) on both the Hero card and Dawn Walk Meetup card.
* **🔗 Zero-Server Masjid & Meetup Share Code (Tab 2):** Export/import your Primary Masjid's full 5-prayer + Jumu'ah schedule and Dawn Walk Meetup Plan via compact `RIJAL-SYNC:...` codes over WhatsApp with zero backend.
* **🧠 Kids Post-Fajr Mini Islamic Quiz (Tab 3):** Daily 3-question Islamic quiz that awards `+1 ⭐` bonus Fajr Star to the selected child upon scoring 2/3 or higher.
* **🗓️ Hijri Calendar & Upcoming Islamic Dates + Nearby Masajid Discovery (Tab 5):** Syncs Hijri holidays via [AlAdhan Islamic Calendar API](https://aladhan.com/islamic-calendar-api) and discovers nearby mosques within 3 km via [OpenStreetMap Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) with 1-tap `+ Import`.

## 9. Credits & Support / تیاری اور رابطہ

<div align="center">

**Yasin Ullah** — *Bannu Software Solutions*

📱 WhatsApp: **0336-1593533**

*Built with sincerity to help revive Fajr in our homes and masajid. May Allah accept it as Sadaqah Jariyah.*

</div>


---

## 🤲 Dua for Acceptance | دعائے قبولیت و التجا

> **وَإِذْ يَرْفَعُ إِبْرَاهِيمُ الْقَوَاعِدَ مِنَ الْبَيْتِ وَإِسْمَاعِيلُ رَبَّنَا تَقَبَّلْ مِنَّا ۖ إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ**
>
> *"Wa idh yarfa'u Ibrāhīmu al-qawā'ida mina al-bayti wa Ismā'īl, Rabbanā taqabbal minnā innaka anta as-Samī'u al-'Alīm."*
>
> **English Translation:** "And [mention] when Ibrāhīm was raising the foundations of the House and Ismā'īl, [saying], 'Our Lord, accept [this] from us. Indeed, You are the Hearing, the Knowing.'" — **Surah Al-Baqarah 2:127**
>
> **اردو ترجمہ:** "اور (وہ وقت بھی یاد کرو) جب ابراہیم (علیہ السلام) اور اسماعیل (علیہ السلام) بیت اللہ کی بنیادیں اٹھا رہے تھے (اور دعا مانگ رہے تھے کہ) **اے ہمارے رب! ہم سے (یہ خدمت) قبول فرما لے، بے شک تو ہی خوب سننے والا، خوب جاننے والا ہے۔**" — **سورۃ البقرۃ ۲:۱۲۷**

**عاجزانہ التجا و دعا (Urdu):**

یا اللہ! یا ارحم الراحمین! یا اکرم الاکرمین! اے ہمارے خالق و مالک، اے بے سہاروں کے سہارے اور اے ٹوٹے دلوں کے ملجا و ماویٰ!

ہم نہایت عاجزی، انکساری، شرمندگی اور شکستہ دلی کے ساتھ تیرے درِ اقدس پر ہاتھ پھیلائے کھڑے ہیں۔ ہماری کوئی اوقات نہیں، ہماری کوئی حیثیت نہیں، نہ ہمارا علم تیرے لائق ہے اور نہ ہماری یہ ٹوٹی پھوٹی محنت تیری عظمت کے شایانِ شان ہے — اگر تیرا فضل و کرم شاملِ حال نہ ہو تو ہم کچھ بھی نہیں۔ یا اللہ! جیسے تو نے سیدنا ابراہیم اور سیدنا اسماعیل علیہما السلام کی اس دعا کو شرفِ قبولیت بخشا تھا، آج اسی سنتِ ابراہیمی کے صدقے، اپنے پیارے حبیب حضرت محمد مصطفیٰ ﷺ کے طفیل، اپنی بے پایاں رحمت سے ہماری اس ناچیز سی کوشش، اس پروجیکٹ اور اس ادنیٰ سی خدمت کو اپنی بارگاہِ عالیہ میں شرفِ قبولیت عطا فرما۔

یا اللہ! اس کام کو ہم سے **قبولِ عامہ، قبولِ تامہ اور قبولِ دائمہ** عطا فرما۔ اسے ہر قسم کے ریا، دکھاوے، عُجب، تکبر، فخر اور نفسانی آمیزش سے پاک رکھ، اور اسے صرف اور صرف اپنی خالص رضا کے لیے خالص بنا دے۔ یا اللہ! ہم سے اس کام کے دوران جو بھی کوتاہیاں، غلطیاں، لغزشیں اور کمی رہ گئی ہوں، تو اپنے عفو و درگزر سے انہیں معاف فرما اور اپنی قدرتِ کاملہ سے انہیں خیر اور نفع سے بدل دے۔

یا اللہ! اس کاوش کو قیامت تک آنے والی پوری امتِ مسلمہ کے لیے علمِ نافع، ہدایت، خیر اور برکت کا ذریعہ بنا دے۔ اسے ہمارے لیے، ہمارے والدین کے لیے، ہمارے اساتذہ، مشائخ، اہلِ خانہ، احباب اور ہر اس شخص کے لیے جس نے اس کام میں ذرہ برابر بھی حصہ لیا یا اس سے فائدہ اٹھایا، **صدقۂ جاریہ، ذخیرۂ آخرت، نجات کا سبب اور تیری رضا و جنت الفردوس میں بلندیِ درجات کا ذریعہ** بنا دے۔ یا اللہ! اس کی وجہ سے ہمیں کبھی مایوسی، تکلیف یا رسوائی نہ دکھا، بلکہ اس کے نور کو دنیا کے کونے کونے تک پہنچا دے اور مرنے کے بعد بھی ہماری قبروں میں اس کی ٹھنڈک اور روشنی پہنچاتا رہ۔

یا اللہ! ہمارے دلوں کو توڑ دے مگر اپنی یاد اور محبت سے جوڑ دے، ہمارے ہاتھوں سے صرف وہی کام لے جو تجھے پسند ہو، اور ہمارا خاتمہ ایمان، عافیت اور تیری مکمل رضا پر فرما۔ یا اللہ! تو ہی سننے والا ہے، تو ہی جاننے والا ہے، تیرے سوا ہمارا کوئی نہیں — پس تو اسے قبول فرما لے، قبول فرما لے، قبول فرما لے!

**آمِین، ثم آمِین، یا رب العالمین، برحمتک یا ارحم الراحمین۔**

**Heartfelt Arabic Supplication:**

*اللَّهُمَّ إِنَّا نَسْأَلُكَ بِذِلَّتِنَا وَعَجْزِنَا وَافْتِقَارِنَا إِلَيْكَ، وَبِاسْمِكَ الْأَعْظَمِ وَرَحْمَتِكَ الَّتِي وَسِعَتْ كُلَّ شَيْءٍ، أَنْ تَتَقَبَّلَ مِنَّا هَذَا الْعَمَلَ الْيَسِيرَ قَبُولًا عَامًّا تَامًّا دَائِمًا خَالِصًا لِوَجْهِكَ الْكَرِيمِ. اللَّهُمَّ اجْعَلْهُ عِلْمًا نَافِعًا، وَصَدَقَةً جَارِيَةً، وَذُخْرًا لَنَا وَلِوَالِدَيْنَا وَلِمَشَايِخِنَا وَلِلْمُسْلِمِينَ أَجْمَعِينَ يَوْمَ لَا يَنْفَعُ مَالٌ وَلَا بَنُونَ إِلَّا مَنْ أَتَى اللَّهَ بِقَلْبٍ سَلِيمٍ. اللَّهُمَّ طَهِّرْ نِيَّاتِنَا مِنَ الرِّيَاءِ وَالْعُجْبِ وَالسُّمْعَةِ، وَاغْفِرْ تَقْصِيرَنَا وَزَلَّاتِنَا، وَانْفَعْ بِهِ عِبَادَكَ إِلَى يَوْمِ الدِّينِ، إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ. آمِينَ يَا رَبَّ الْعَالَمِينَ.*

**Humble English Dua:**

*O Allah, Most Merciful of all who show mercy, we stand before You in utter humility, helplessness, and need — fully aware that our knowledge is small, our effort is imperfect, and we have nothing worthy of Your Majesty except Your boundless grace. Just as You accepted the supplication of Prophet Ibrahim and Prophet Ismail (peace be upon them), we beg You, for the sake of Your beloved Messenger ﷺ and Your infinite mercy, to accept this humble work from us with **complete, universal, and everlasting acceptance (Qabool-e-Aama, Taama, and Daima)**.*

*Purify our intentions from every trace of showing off, pride, or self-admiration, and make it purely for Your noble Countenance. Forgive every shortcoming, mistake, and oversight in it. Make it beneficial knowledge, a source of guidance for the Ummah until the Day of Judgment, and an enduring charity (Sadaqah Jariyah), a treasure for the Hereafter, and a means of forgiveness and elevation for us, our parents, our teachers, our elders, our families, and everyone who contributed to or benefited from it. Indeed, You alone are the All-Hearing, the All-Knowing. **Ameen, thumma Ameen, Ya Rabbal Alameen.***
