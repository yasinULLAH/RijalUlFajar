# 🕌 Rijal al-Fajr (رجال الفجر) — Dawn Prayer Community PWA

<div align="center">

**A Single-File, Offline-First, Mobile-First Progressive Web App (PWA) for Waking Up Together for Fajr Prayer**  
**دوستوں، اہلِ خانہ اور بچوں کے ساتھ باجماعت فجر کی نماز کے لیے ایک مکمل آف لائن موبائل ایپ**

![Architecture](https://img.shields.io/badge/Architecture-Single--File%20HTML5-0F6B50?style=for-the-badge)
![Database](https://img.shields.io/badge/Database-IndexedDB%20v2-D97706?style=for-the-badge)
![PWA](https://img.shields.io/badge/PWA-Installable%20Offline--First-10B981?style=for-the-badge)
![Languages](https://img.shields.io/badge/Languages-English%20%7C%20اردو%20%7C%20العربية-0A523D?style=for-the-badge)

</div>

---

## 📖 Table of Contents / فہرستِ مضامین

1. [Overview & Inspiration / تعارف اور پس منظر](#1-overview--inspiration--تعارف-اور-پس-منظر)
2. [Screenshots & Visual Tour / ایپ کے اسکرین شاٹس](#2-screenshots--visual-tour--ایپ-کے-اسکرین-شاٹس)
3. [Architecture & Technical Stack / سافٹ ویئر ڈھانچہ](#3-architecture--technical-stack--سافٹ-ویئر-ڈھانچہ)
4. [Complete Module-by-Module Guide / تمام ماڈیولز کی مکمل تفصیل](#4-complete-module-by-module-guide--تمام-ماڈیولز-کی-مکمل-تفصیل)
5. [Cross-Module Data Flow & Ripple Effects / تمام حصوں کا باہمی ربط](#5-cross-module-data-flow--ripple-effects--تمام-حصوں-کا-باہمی-ربط)
6. [IndexedDB v2 Schema / آف لائن ڈیٹابیس کا ڈھانچہ](#6-indexeddb-v2-schema--آف-لائن-ڈیٹابیس-کا-ڈھانچہ)
7. [PWA Installation & Hosting Guide / ایپ انسٹال اور ہوسٹ کرنے کا طریقہ](#7-pwa-installation--hosting-guide--ایپ-انسٹال-اور-ہوسٹ-کرنے-کا-طریقہ)
8. [Backup, Restore & Demo Mode / بیک اپ، ری اسٹور اور ڈیمو موڈ](#8-backup-restore--demo-mode--بیک-اپ-ری-اسٹور-اور-ڈیمو-موڈ)
9. [Credits & Support / تیاری اور رابطہ](#9-credits--support--تیاری-اور-رابطہ)

---

## 1. Overview & Inspiration / تعارف اور پس منظر

### 🇬🇧 English
**Rijal al-Fajr (رجال الفجر)** is a production-ready, mobile-first Progressive Web App inspired by the viral Islamic dawn prayer movement that originated at **Masjid Abi Bakr al-Siddiq** in **Bordj Bou Arréridj, eastern Algeria**, initiated by Quran teacher **Omar Aissaoui** with a small circle of children and later spreading worldwide (*Nashama al-Fajr* in Jordan, *Fursan al-Fajr* in Morocco, *Rijalat al-Fajr* in Egypt, and beyond).

Designed with a **React Native-like mobile interface** (frosted-glass top header, 5-tab bottom navigation bar on mobile, adaptive side rail on desktop, tactile press feedback, bottom-sheet modals, and toast alerts), the entire application runs from a **single self-contained HTML file** (`rijal-al-fajr.html`) backed by **IndexedDB v2** for 100% private, offline-first persistence.

### 🇵🇰 اردو
**رجال الفجر (Rijal al-Fajr)** ایک جدید، تیز رفتار اور مکمل طور پر آف لائن چلنے والی موبائل فرسٹ ایپ ہے جو الجزائر کے صوبے برج بوعریریج کی مسجدِ ابی بکر صدیق سے شروع ہونے والی عالمی فجر تحریک سے متاثر ہو کر بنائی گئی ہے۔ اس کا مقصد مسلمانوں، دوستوں، والدین اور بچوں کو فجر کی نماز باجماعت ادا کرنے، رات کو جلدی سونے، صبح کے اذکار، تلاوتِ قرآن اور چالیس دن تکبیرِ اولیٰ کے چیلنج پر کاربند رکھنا ہے۔ پوری ایپ ایک ہی فائل (`rijal-al-fajr.html`) پر مشتمل ہے اور آپ کا تمام ڈیٹا آپ کے اپنے موبائل یا کمپیوٹر میں محفوظ رہتا ہے۔

---

## 2. Screenshots & Visual Tour / ایپ کے اسکرین شاٹس

> Explore the live **Rijal al-Fajr (رجال الفجر)** interface across all 5 core modules — from the astronomical Dawn Countdown and 40-Day Takbir al-Ula Challenge to the Wake Squad, Kids Fajr Heroes Certificates, Full Arabic Adhkar, Qibla Compass, and Analytics Insights.  
> **رجال الفجر** کے تمام بنیادی حصوں — فجر کا لائیو کاؤنٹ ڈاؤن، 40 دن کا تکبیرِ اولیٰ چیلنج، فجر اسکواڈ، بچوں کے فجر ہیروز سرٹیفکیٹ، مکمل مسنون اذکار، قبلہ کمپاس اور تفصیلی رپورٹس کا بصری تعارف۔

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
      <strong>5. Ibadah &amp; Alarm Studio — Morning Adhkar</strong><br/>
      <sub>Adhkar • Tasbih • Sleep • Alarm • Full Authentic Arabic Texts</sub><br/><br/>
      <a href="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_47_AM3.png">
        <img src="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_47_AM3.png" alt="Rijal al-Fajr — Ibadah Studio with Morning and Evening Adhkar Cards" width="100%"/>
      </a>
    </td>
    <td width="50%" align="center" valign="top">
      <strong>6. Masjid Hub, Qibla Finder &amp; Analytics</strong><br/>
      <sub>Consistency Chart • Share Streak PNG • Live Qibla • Local Masajid</sub><br/><br/>
      <a href="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_48_AM4.png">
        <img src="Rijal-al-Fajr-%E2%80%A2-%D8%B1%D8%AC%D8%A7%D9%84-%D8%A7%D9%84%D9%81%D8%AC%D8%B1-%E2%80%94-Dawn-Prayer-Companion-11-30-2026_09_48_AM4.png" alt="Rijal al-Fajr — Masjid Hub, Qibla Direction Compass, Analytics Graph, and Backup Tools" width="100%"/>
      </a>
    </td>
  </tr>
</table>

| # | Screen / View | Key Highlights Shown in Screenshot |
|---|---|---|
| **1** | **Today Dashboard (Upper)** | Astronomical countdown to Fajr, Tahajjud time, 7-slot prayer bar, 4 prayer modes, spiritual boosters, Post-Fajr Quran stepper, and companion chips. |
| **2** | **Today Dashboard (Lower)** | Daily reflection input, 4 Quick Action jump cards, interactive 40-Day Takbir al-Ula Challenge grid, and Prophetic Fajr Hadith card. |
| **3** | **Fajr Circle & Wake Squad** | Live roll-call KPIs, Dawn Walk meetup time/location, role filters, member status cards, and 1-tap WhatsApp wake-up broadcast. |
| **4** | **Kids Fajr Heroes (`أبطال الفجر`)** | Child profile switcher, Star Bank (`-1` / `+1`), Rewards Shop, Post-Fajr Quran Halqa tracker, and live downloadable `900×580` Dawn Hero Certificate. |
| **5** | **Ibadah & Alarm Studio** | Segmented `Adhkar / Tasbih / Sleep / Alarm` navigation, Morning/Evening filter, completion progress bar, and full Arabic Adhkar cards (`Ayat al-Kursi`, 3 Quls, `Sayyid al-Istighfar`, etc.). |
| **6** | **Masjid & Stats (Insights)** | 4 KPIs, Chart.js consistency graph with Share Streak PNG, Reflection Journal, Qibla Compass (`255° from North`, `3,289 km`), Local Masjid Hub, Movement Story, and JSON/PWA tools. |

> 💡 **Try it now:** Launch the live web app at **[GitHub Pages](https://yasinullah.github.io/RijalUlFajar/)** or download the offline **Android APK** & **Windows EXE** builds from **[Latest Releases](https://github.com/yasinULLAH/RijalUlFajar/releases/latest)**.

---

## 3. Architecture & Technical Stack / سافٹ ویئر ڈھانچہ

- **Single-File Portable Core:** `rijal-al-fajr.html` (HTML5 + CSS3 Custom Properties + Vanilla ES6+ JavaScript).
- **UI & Visual Libraries:** Tailwind CSS v3.4.17, Lucide Icons v0.460.0, Chart.js v4.4.1, Canvas Confetti v1.9.3, Google Fonts (`Inter`, `Amiri`, `Noto Nastaliq Urdu`).
- **Offline Storage:** Native **IndexedDB v2** (`RijalAlFajrDB`) with 9 object stores and an automatic `localStorage` fallback for restricted environments.
- **PWA Capabilities:** Runtime canvas-rendered `192×192` & `512×512` PNG app icons embedded into a dynamic Web App Manifest (`data:application/manifest+json`), `apple-mobile-web-app-capable`, `beforeinstallprompt` 1-tap native install, online/offline indicator dot, and a downloadable companion `sw.js` Service Worker for HTTPS hosting.
- **Themes (3 Switchable Palettes):**
  - **Daylight (Default):** Crisp light-first high-contrast emerald & gold palette.
  - **Fajr Pre-Dawn Dark:** Low-glare twilight navy theme engineered for 4:30 AM use.
  - **Emerald Classic:** Soft sage-tinted daylight aesthetic.
- **Languages (3 Live Locales):** English (`LTR`), اردو (`RTL`), and العربية (`RTL`) with instant 1-tap switching and automatic Hijri + Gregorian date display.

---

## 4. Complete Module-by-Module Guide / تمام ماڈیولز کی مکمل تفصیل

### Tab 1: 🌅 Today (`آج کا فجر`)
1. **Live Dawn Countdown & 7-Slot Prayer Times Hero Card:**
   - Calculates accurate astronomical times for **Fajr, Fajr Jama'at, Sunrise, Dhuhr, Asr, Maghrib, and Isha** using NOAA/PrayTimes solar angle equations.
   - Supports **5 Calculation Methods** (Karachi 18°/18°, Muslim World League, Umm al-Qura, ISNA, Egyptian) and **Asr Juristic Method** (Hanafi 2× shadow or Standard 1× shadow).
   - Supports **12 City Presets** (Bannu, Islamabad, Lahore, Karachi, Bordj Bou Arréridj, Amman, Makkah, Madinah, Cairo, Istanbul, London, New York), manual coordinates, or **Device GPS Detection**.
   - **Primary Masjid Iqamah Sync:** Option in Settings to override the auto-calculated Jama'at offset with your Primary Masjid's exact Fajr Iqamah time.
   - Displays a live second-by-second countdown to the next Fajr Jama'at alongside your **Current Streak** and **Best Streak**.
2. **One-Tap Daily Fajr Check-In:**
   - Choose prayer mode: **Masjid Jama'at**, **Masjid (Solo)**, **Family Jama'at**, or **Prayed at Home**.
   - Toggle 4 spiritual boosters: **Takbir al-Ula (تکبیرِ اولیٰ)**, **2 Sunnah Fajr**, **Morning Adhkar**, and **Ishraq / Duha**.
   - Log **Post-Fajr Quran Pages** with `+/-` stepper buttons.
   - Select **Companions** (friends, family, children) who prayed with you today, plus an optional **Daily Reflection / Dua Note**.
   - Saving triggers a celebratory Web Audio chime + confetti and persists to IndexedDB.
3. **Quick Action Shortcuts Strip:**
   - Instant jumps to **Wake Squad** (shows how many are awake/at masjid), **Sleep Early** (shows tonight's target bedtime), **Adhkar & Tasbih** (shows daily progress & dhikr count), and **Qibla Finder** (shows exact bearing degrees from North).
4. **40-Day Takbir al-Ula Challenge Grid:**
   - Interactive 40-day visual matrix (color-coded for Masjid vs. Home, with ⭐ for Takbir al-Ula and a gold ring on Today).
   - Tap any past or present cell to toggle/backfill a day; tap **Restart 40-Day Window** to begin a fresh 40-day cycle.
5. **Prophetic Motivation Card:**
   - Authentic Fajr Hadiths from *Sahih Muslim*, *Sunan Abi Dawud*, and *Jami' at-Tirmidhi* with a **Next Reminder** cycler.

### Tab 2: 👥 Fajr Circle & Wake Squad (`رفقائے فجر`)
1. **Roll Call KPI Strip:** Live counts of **Squad Size**, **Awake Today**, and **At Masjid 🕌**.
2. **Dawn Walk & Meetup Planner:** Set a neighborhood meeting point (e.g., *Main Gate / Street Corner*) and departure time. Automatically included inside your WhatsApp wake-up broadcast.
3. **Member Management (Full CRUD):** Add, **Edit**, or Delete companions with Name, Role (`Friend`, `Child`, `Family`, `Imam / Teacher`), optional Age, WhatsApp phone number, and Avatar.
4. **Live Morning Roll Call & Filtering:** Filter by role; tap any member's status pill to cycle `Sleeping 😴` → `Awake ☀️` → `At Masjid 🕌`.
5. **1-Tap WhatsApp Wake-Up Nudge & Group Broadcast:** Send a personalized Fajr reminder directly to any member's WhatsApp (or copy to clipboard if no phone is saved), or broadcast a ready-made group message with your Primary Masjid name, Jama'at time, and Dawn Walk meetup spot.

### Tab 3: ✨ Kids Heroes Hub (`أبطال الفجر`)
1. **Child Selector & Star Bank:** Switch between children in your circle; view each child's **Star Bank**, streak, total Fajrs, and rank progression:
   - 🌟 *Fajr Spark (1–6 Stars)* → 🌅 *Dawn Walker (7–19 Stars)* → 🛡️ *Masjid Knight (20–39 Stars)* → 👑 *40-Day Fajr Hero (40+ Stars)*.
2. **Instant Star Awarding:** Award `+1 Fajr Star ⭐` directly with chime + confetti celebration.
3. **Fajr Star Rewards Shop:** Create custom family/masjid rewards (e.g., *Ice Cream Treat*, *Storybook*, *Bicycle*) with star costs; redeem stars when unlocked and track how many times each reward was claimed.
4. **Post-Fajr Quran Halqa Log:** Record daily Surahs/lessons recited or memorized by your children's dawn circle (inspired by Ustadh Omar Aissaoui's Masjid Abi Bakr al-Siddiq circle).
5. **Printable Fajr Hero Certificate Generator:** Dynamically renders a high-resolution `900×580` HTML5 Canvas award certificate featuring Arabic & English calligraphy, child's name, star count, streak, primary masjid, and date — downloadable as a **PNG** for printing or WhatsApp sharing.

### Tab 4: 📿 Ibadah & Alarm (`عبادت و الارم`)
1. **Morning Adhkar (`أذكار الصباح`):** Complete authentic Arabic text (full Ayat al-Kursi, 3 Quls, full Sayyid al-Istighfar, Morning Gratitude, Bismillah protection, SubhanAllahi wa bihamdihi) with English & Urdu meanings, interactive tap-to-count buttons, daily progress bar, and reset button.
2. **Tactile Digital Tasbih Counter:** Large thumb-friendly orb with 6 presets (SubhanAllah 33, Alhamdulillah 33, Allahu Akbar 34, Astaghfirullah 100, Durood 100, La ilaha illallah 100), soft sound + mobile haptic vibration (`navigator.vibrate`), celebration on target completion, and persistent **Today's Total** & **Lifetime Dhikr** counters.
3. **Sunnah Early Sleep Calculator & Screen-Off Guard:**
   - Adjust your sleep goal slider (`6.0` to `9.0` hrs) to auto-calculate your ideal **Bedtime** and **Phone Screen-Off Time** based on tomorrow's Fajr Adhan.
   - Log tonight's bedtime, screen-off time, and 4-item **Sunnah Before Sleep** checklist (*Wudu, Ayat al-Kursi, Phone away from bed, Sincere Fajr Niyyah*) with a 7-day history list.
4. **Fajr Dawn Chime Alarm Studio:**
   - Synthesized Web Audio alarm (reusing a single leak-free `AudioContext`) with 3 melodies (*Peaceful Dawn Chime*, *Melodic Fajr Call*, *Energetic Wake Bell*).
   - **Sync 20m before Fajr** 1-tap button, **Preview Sound**, **Test Dhikr Dismiss**, **Screen Wake Lock** toggle (keeps display/alarm active overnight), and an interactive ringing modal requiring **3 taps of the Waking-Up Dhikr** to dismiss (plus a **5-Minute Snooze** option).

### Tab 5: 📊 Masjid, Qibla & Insights (`مسجد و رپورٹ`)
1. **Analytics KPIs & 14-Day Chart.js Graph:** Tracks **Total Fajrs**, **Masjid Rate %**, **Takbir al-Ula %**, and **Total Quran Pages**, plotted as a dual-axis 14-day Bar + Line chart.
2. **Shareable Streak PNG Card:** Generates and downloads an `800×450` social status image showcasing your Fajr streak, total Fajrs, best streak, and city.
3. **Qibla Direction Compass:** Calculates exact spherical-trigonometry bearing to the Holy Kaaba (`21.4225°N, 39.8262°E`) and Haversine distance in kilometers with an animated visual compass needle.
4. **Local Masjid Directory (Full CRUD):** Add, **Edit**, Delete, and **Set Primary** local mosques with Fajr Adhan/Iqamah times, Kids Circle badge, and Post-Fajr activities.
5. **Verified Movement Story & 5-Step Local Launch Blueprint:** Concise factual background of *Rijal al-Fajr* plus a practical 5-step guide to start a Fajr circle in your own neighborhood masjid.
6. **PWA Install Center & Data Management:** One-click PWA install / platform guide, downloadable `sw.js`, **Load 14-Day Demo**, **Export JSON**, **Import JSON**, and confirmation-guarded **Reset All Data**.

---

## 5. Cross-Module Data Flow & Ripple Effects / تمام حصوں کا باہمی ربط

| Action Performed | Immediate Effects Across the App |
|---|---|
| **Log / Update Today's Fajr with Companions** | Updates `checkins` store → recalculates Hero Streak & Best Streak → lights up Today's cell in the 40-Day Grid → reconciles added/removed companions in `circle` (auto-adjusting their Fajr count, streak, Masjid status, and **Kids Star Bank**) → updates 14-Day Chart & KPIs. |
| **Change City / Coordinates / Calculation Method / Asr Method** | Updates `profile` → recalculates all 7 prayer times → updates live countdown → recalculates **Qibla Bearing & Distance** → updates **Recommended Bedtime & Screen-Off Time** → syncs Alarm timezone. |
| **Set Primary Masjid + Enable Masjid Iqamah Sync** | Updates Hero Jama'at time & badge → updates **WhatsApp Broadcast** mosque name & time → updates **Kids Certificate** mosque name → updates Desktop sidebar mosque preview. |
| **Award Star or Redeem Kid Reward** | Updates child's `stars` in `circle` and `claimedCount` in `kidsRewards` → updates child's rank progress bar → redraws **Fajr Hero Certificate** live. |
| **Complete Adhkar or Tap Digital Tasbih** | Persists to `adhkarProgress` / `tasbihLogs` & `profile.lifetimeTasbih` → updates Today's Quick Action badge in real time. |

---

## 6. IndexedDB v2 Schema / آف لائن ڈیٹابیس کا ڈھانچہ

Database Name: **`RijalAlFajrDB`** (Version `2`)

| Object Store | Key Path | Stored Records |
|---|---|---|
| `profile` | `id` (`"main"`) | User name, city/lat/lng/tz, calc & Asr methods, Jama'at offset, Masjid Iqamah toggle, theme, language, challenge start date, sleep goal, alarm settings, meetup plan, lifetime Tasbih count. |
| `checkins` | `date` (`YYYY-MM-DD`) | Daily Fajr status, prayer mode, Takbir al-Ula, 2 Sunnah, Adhkar, Ishraq/Duha, Quran pages, companion IDs, reflection note, timestamp. |
| `circle` | `id` (auto) | Squad members (friends, children, family, imam), age, phone, avatar, streak, total Fajrs, child stars, daily roll-call status. |
| `kidsRewards` | `id` (auto) | Custom reward titles, star costs, icons, claim counts. |
| `sleepLogs` | `date` (`YYYY-MM-DD`) | Bedtime, screen-off time, Sunnah pre-sleep checklist count. |
| `mosques` | `id` (auto) | Masjid name, area, Adhan & Iqamah times, post-Fajr activities, Kids Circle flag, Primary flag. |
| `adhkarProgress` | `date` (`YYYY-MM-DD`) | Per-dhikr tap counts for Morning Adhkar. |
| `tasbihLogs` | `date` (`YYYY-MM-DD`) | Daily total Digital Tasbih dhikr count. |
| `halqaSessions` | `id` (auto) | Post-Fajr Kids Quran Halqa Surah/lesson records and dates. |

---

## 7. PWA Installation & Hosting Guide / ایپ انسٹال اور ہوسٹ کرنے کا طریقہ

1. **Instant Local Use:** Double-click `rijal-al-fajr.html` in any modern browser (Chrome, Edge, Safari, Firefox). All data persists locally in IndexedDB.
2. **Full Installable PWA (HTTPS Hosting):**
   - Upload `rijal-al-fajr.html` (renamed to `index.html` if desired) and `sw.js` together to any free HTTPS host (**GitHub Pages**, **Netlify**, **Vercel**, or **Cloudflare Pages**).
   - Open the HTTPS link on **Android Chrome** or **Desktop Chrome/Edge** and tap the **Install** button in the top bar (or sidebar) for 1-tap native app installation.
   - On **iPhone / iPad Safari**, tap **Share → Add to Home Screen → Add**.

---

## 8. Backup, Restore & Demo Mode / بیک اپ، ری اسٹور اور ڈیمو موڈ

- **Load 14-Day Demo:** Found under **Masjid & Stats → Data, PWA & Backup Tools**. Populates 13 realistic days of Fajr check-ins so you can preview the 40-day grid and 14-day chart immediately.
- **Export JSON:** Downloads a complete timestamped backup (`rijal-al-fajr-backup-YYYY-MM-DD.json`) of all IndexedDB stores.
- **Import JSON:** Restores any exported backup cleanly across devices.
- **Reset All Data:** Guarded by a confirmation modal; wipes IndexedDB and restores clean starter defaults.

---

## 9. Credits & Support / تیاری اور رابطہ

<div align="center">

**Yasin Ullah** — *Bannu Software Solutions*  
📱 WhatsApp: **0336-1593533**

*Built with sincerity to help revive Fajr in our homes and masajid. May Allah accept it as Sadaqah Jariyah.*

</div>
