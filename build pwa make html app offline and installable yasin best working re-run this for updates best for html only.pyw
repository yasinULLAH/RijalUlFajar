import os
import sys
import json
import re
import hashlib
from PIL import Image
from bs4 import BeautifulSoup

# Windows consoles default to cp1252 and crash on the emoji status output.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SOURCE_LOGO_PATH = r"logo.png"
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
APP_NAME = "Rijal al-Fajr • رجال الفجر — Dawn Prayer Companion"
SHORT_NAME = "Rijal al-Fajr"
APP_DESCRIPTION = (
    "Rijal al-Fajr (رجال الفجر) — Production mobile-first Islamic community PWA "
    "to wake up for Fajr together with friends, family, and children."
)
BACKGROUND_COLOR = "#F4F7F6"
THEME_COLOR = "#0F6B50"
VERSION = "1.0.9"

# Never precache these: the build script rewrites them on every run, and
# version.json must always be fetched from the network to detect updates.
SKIP_FILES = {"version.json", "sw.js", "version.txt"}
# Dev artifacts that must not bloat the precache (design screenshots, docs).
SKIP_PREFIXES = ("Rijal-al-Fajr",)
# Packaging/build tooling that lives in the repo but is not part of the web app.
EXCLUDED_DIRS = {"build", "dist", "release", "release-assets", "node_modules", "__pycache__"}
ALLOWED_ASSET_EXTS = {
    ".html", ".htm", ".css", ".js", ".mjs", ".json",
    ".png", ".jpg", ".jpeg", ".webp", ".svg", ".ico",
    ".woff", ".woff2", ".ttf", ".mp3", ".wav", ".ogg",
}

def get_file_hash(path):
    hasher = hashlib.md5()
    try:
        with open(path, 'rb') as f:
            buf = f.read()
            hasher.update(buf)
        return hasher.hexdigest()
    except Exception as e:
        print(f"   ❌ Could not hash file {os.path.basename(path)}: {e}")
        return None

def generate_favicon(source_path, output_dir):
    print("--- 1A. Generating favicon.ico ---")
    favicon_path = os.path.join(output_dir, "favicon.ico")
    try:
        with Image.open(source_path) as logo:
            logo = logo.convert("RGBA")
            logo.thumbnail((64, 64))  # Standard favicon size
            logo.save(favicon_path, format="ICO", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
        print(f"✅ Created: favicon.ico")
        file_hash = get_file_hash(favicon_path)
        return {"url": "favicon.ico", "revision": file_hash} if file_hash else None
    except Exception as e:
        print(f"❌ Error generating favicon.ico: {e}")
        return None

def generate_pwa_icons(source_path, output_dir):
    print("--- 1. Generating PWA Icons ---")
    if not os.path.exists(source_path):
        print(f"❌ Error: Source logo not found at '{source_path}'.")
        return [], []
    icon_sizes = [72, 96, 128, 144, 152, 192, 384, 512]
    generated_icons = []
    icon_metadata = []
    try:
        with Image.open(source_path) as logo:
            logo = logo.convert("RGBA")
            for size in icon_sizes:
                filename = f"icon-{size}.png"
                output_path = os.path.join(output_dir, filename)
                canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
                logo_copy = logo.copy()
                logo_copy.thumbnail((size, size))
                left = (size - logo_copy.width) // 2
                top = (size - logo_copy.height) // 2
                canvas.paste(logo_copy, (left, top))
                canvas.save(output_path, "PNG")
                print(f"✅ Created: {filename}")
                file_hash = get_file_hash(output_path)
                if file_hash:
                    generated_icons.append({"url": filename, "revision": file_hash})
                icon_metadata.append({"src": filename, "sizes": f"{size}x{size}", "type": "image/png"})
        return generated_icons, icon_metadata
    except Exception as e:
        print(f"❌ Error generating icons: {e}")
        return [], []

def find_html_files(project_dir):
    print("\n--- 2. Discovering HTML Files ---")
    html_files = []
    for root, _, files in os.walk(project_dir):
        parts = os.path.normpath(root).split(os.sep)
        if any(part.startswith('.') or part in EXCLUDED_DIRS for part in parts):
            continue
        for file in files:
            if file.lower().endswith((".html", ".htm")):
                html_files.append(os.path.join(root, file))
    if not html_files:
        print("❌ Error: No HTML files found.")
    else:
        print(f"✅ Found {len(html_files)} HTML file(s).")
    return html_files

def build_precache_list(project_dir, generated_icons):
    """Hash the FINAL files, so call this only after every file is generated.

    Hashing before index.html / manifest.json / pwa-register.js are rewritten
    leaves stale revisions in sw.js, which makes the browser keep serving the
    old page from cache.
    """
    print(f"\n--- 6. Hashing Final Files for Precache ---")
    precache_list = generated_icons[:]
    existing_urls = {entry['url'] for entry in precache_list}

    for root, _, files in os.walk(project_dir):
        parts = os.path.normpath(root).split(os.sep)
        if any(part.startswith('.') or part in EXCLUDED_DIRS for part in parts):
            continue
        for file in files:
            file_path = os.path.join(root, file)
            relative_path = os.path.relpath(file_path, project_dir).replace("\\", "/")
            if relative_path in existing_urls or relative_path in SKIP_FILES:
                continue
            if os.path.splitext(file)[1].lower() not in ALLOWED_ASSET_EXTS:
                continue
            if file.startswith(SKIP_PREFIXES):
                continue
            file_hash = get_file_hash(file_path)
            if file_hash:
                precache_list.append({"url": relative_path, "revision": file_hash})
                existing_urls.add(relative_path)
    print(f"✅ Hashed {len(precache_list)} files for precache.")
    return precache_list

def create_manifest(output_dir, icon_metadata, html_files):
    print("\n--- 3. Creating manifest.json ---")
    start_url, app_title_from_html = "index.html", None
    potential_mains = [f for f in html_files if "index.html" in f.lower()] or html_files
    if not potential_mains:
        print("❌ Error: No suitable start file (like index.html) found.")
        return
    start_file_path = potential_mains[0]
    start_url = os.path.relpath(start_file_path, output_dir).replace("\\", "/")
    try:
        with open(start_file_path, 'r', encoding='utf-8', errors='ignore') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
            if soup.title and soup.title.string:
                app_title_from_html = soup.title.string.strip()
                print(f"✅ Detected App Title: '{app_title_from_html}'")
    except Exception as e:
        print(f"⚠️ Could not read title from HTML: {e}")
    manifest = {
        "name": app_title_from_html or APP_NAME,
        "short_name": SHORT_NAME,
        "description": APP_DESCRIPTION,
        "start_url": start_url,
        "display": "standalone",
        "background_color": BACKGROUND_COLOR,
        "theme_color": THEME_COLOR,
        "orientation": "portrait-primary",
        "icons": icon_metadata
    }
    with open(os.path.join(output_dir, "manifest.json"), 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2)
    print(f"✅ Created: manifest.json")

def create_service_worker(output_dir, precache_list):
    print("\n--- 4. Creating sw.js (Service Worker) ---")
    sw_template = f"""
// Auto-generated by PWA builder script.
importScripts('https://storage.googleapis.com/workbox-cdn/releases/7.0.0/workbox-sw.js');

if (workbox) {{
    console.log(`Workbox is loaded.`);

    // Activate new versions immediately and take control of open pages, so the
    // page's controllerchange handler can apply the update with ONE reload.
    self.addEventListener('install', (event) => {{
        self.skipWaiting();
    }});

    self.addEventListener('activate', (event) => {{
        event.waitUntil(self.clients.claim());
    }});

    self.addEventListener('message', (event) => {{
      if (event.data && event.data.type === 'SKIP_WAITING') {{
        console.log('Service Worker received SKIP_WAITING message, activating now.');
        self.skipWaiting();
      }}
    }});

    workbox.precaching.precacheAndRoute({json.dumps(precache_list, indent=4)});

    workbox.routing.registerRoute(
        ({{request}}) => request.destination === 'style' || request.destination === 'script',
        new workbox.strategies.StaleWhileRevalidate({{ cacheName: 'asset-cache' }})
    );

    workbox.routing.registerRoute(
        ({{request}}) => request.destination === 'image',
        new workbox.strategies.CacheFirst({{
            cacheName: 'image-cache',
            plugins: [ new workbox.expiration.ExpirationPlugin({{ maxEntries: 60, maxAgeSeconds: 30 * 24 * 60 * 60 }}) ],
        }})
    );

    workbox.routing.setCatchHandler(async ({{event}}) => {{
        if (event.request.destination === 'document') {{
            return await caches.match('offline.html') || Response.error();
        }}
        return Response.error();
    }});

}} else {{
    console.log(`Workbox failed to load.`);
}}
"""
    with open(os.path.join(output_dir, "sw.js"), 'w', encoding='utf-8') as f:
        f.write(sw_template.strip())
    print("✅ Created: sw.js")

def create_pwa_register(output_dir):
    """Create the external pwa-register.js file.

    The generated file must never be able to cause a reload loop:

    * exactly ONE script URL is registered. Alternating URLs (for example
      './sw.js' vs './sw.js?v=123') make the browser treat every page load as a
      brand new version, which installs, activates, fires controllerchange and
      reloads - forever;
    * the page only reloads when an update replaces an EXISTING controller, so a
      first install never reloads;
    * reloads are throttled through sessionStorage, so even a pathological
      browser state cannot spin the page.

    It also uses the native API only (no Workbox ESM import from a CDN), so
    registration keeps working offline and on servers with strict MIME types.
    """
    print("\n--- 5A. Creating pwa-register.js ---")
    register_content = """\
// PWA service worker registration.
// Auto-generated by the PWA builder script - do not edit manually.
//
// Safe-by-design rules:
//   * ONE script URL only - never register './sw.js' and './sw.js?v=...'
//     side by side, that makes the browser install a "new" version on every
//     page load and reloads the page in an endless loop.
//   * no reload on the first install (there was no controller to replace).
//   * reloads are throttled, so a bad state can never spin forever.
(function () {
  'use strict';

  if (!('serviceWorker' in navigator)) return;

  var SW_URL = './sw.js';
  var RELOAD_KEY = 'pwa-register-last-reload';
  var RELOAD_COOLDOWN_MS = 30000;
  var hadController = !!navigator.serviceWorker.controller;
  var reloading = false;

  function allowReload() {
    try {
      var last = Number(window.sessionStorage.getItem(RELOAD_KEY) || 0);
      if (last && Date.now() - last < RELOAD_COOLDOWN_MS) return false;
      window.sessionStorage.setItem(RELOAD_KEY, String(Date.now()));
    } catch (e) {}
    return true;
  }

  navigator.serviceWorker.addEventListener('controllerchange', function () {
    if (reloading || !hadController || !allowReload()) return;
    reloading = true;
    window.location.reload();
  });

  function activateWhenReady(reg) {
    if (!reg) return;
    if (reg.waiting && navigator.serviceWorker.controller) {
      reg.waiting.postMessage({ type: 'SKIP_WAITING' });
      return;
    }
    reg.addEventListener('updatefound', function () {
      var incoming = reg.installing;
      if (!incoming) return;
      incoming.addEventListener('statechange', function () {
        if (incoming.state === 'installed' && navigator.serviceWorker.controller) {
          incoming.postMessage({ type: 'SKIP_WAITING' });
        }
      });
    });
  }

  function register() {
    navigator.serviceWorker.register(SW_URL, { updateViaCache: 'none' })
      .then(function (reg) {
        activateWhenReady(reg);
        return reg.update().catch(function () {});
      })
      .catch(function () {});
  }

  if (document.readyState === 'complete') register();
  else window.addEventListener('load', register);
})();
"""
    with open(os.path.join(output_dir, "pwa-register.js"), 'w', encoding='utf-8') as f:
        f.write(register_content)
    print("✅ Created: pwa-register.js")

def _strip_inline_sw_registration(content):
    """Remove only small, purpose-built inline service-worker registration snippets.

    The main application bundle may legitimately reference
    ``navigator.serviceWorker``. A pattern that matches any inline script
    containing those keywords deletes the entire app, so anything larger than
    INLINE_SW_MAX_CHARS is always left untouched.
    """
    INLINE_SW_MAX_CHARS = 4000
    block_re = re.compile(
        r'<script\b(?![^>]*\bsrc\s*=)[^>]*>(?:(?!</script>).)*?</script\s*>',
        re.IGNORECASE | re.DOTALL,
    )
    sw_marker_re = re.compile(
        r'workbox-window|navigator\s*\.\s*serviceWorker|wb\.register|messageSW',
        re.IGNORECASE,
    )

    def _replace(match):
        block = match.group(0)
        if len(block) > INLINE_SW_MAX_CHARS:
            return block
        return '' if sw_marker_re.search(block) else block

    return block_re.sub(_replace, content)


def update_html_files(html_files):

    print("\n--- 5B. Updating HTML Files ---")
    import time
    version_data = {"version": int(time.time())}
    with open(os.path.join(PROJECT_DIR, "version.json"), 'w', encoding='utf-8') as f:
        json.dump(version_data, f)
        
    manifest_link_str = '<link rel="manifest" href="manifest.json">'
    favicon_link_str = '<link rel="icon" type="image/x-icon" href="favicon.ico">'
    sw_script_tag = '<script type="module" src="./pwa-register.js"></script>'

    _pwa_src_re = re.compile(r'<script\b[^>]*\bsrc\s*=\s*(["\'])[^"\']*pwa-register[^"\']*\1[^>]*>\s*</script\s*>', re.IGNORECASE)

    _register_file = os.path.join(PROJECT_DIR, 'pwa-register.js')
    _register_alt = os.path.join(PROJECT_DIR, 'assets', 'js', 'pwa-register.js')
    if not os.path.exists(_register_file) and os.path.exists(_register_alt):
        _register_file = _register_alt

    for html_path in html_files:
        try:
            with open(html_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()

            _rel = os.path.relpath(_register_file, os.path.dirname(os.path.abspath(html_path))).replace('\\', '/')
            if not _rel.startswith('.'):
                _rel = './' + _rel

            # drop any old inline service-worker registration
            updated = _strip_inline_sw_registration(content)

            _kept = [False]
            def _set_src(m):
                if _kept[0]:
                    return ''
                _kept[0] = True
                return re.sub(r'src\s*=\s*(["\'])[^"\']*\1', 'src="%s"' % _rel, m.group(0), count=1)
            if _pwa_src_re.search(updated):
                updated = _pwa_src_re.sub(_set_src, updated)
            else:
                _tag = sw_script_tag
                _tag = re.sub(r'src\s*=\s*(["\'])[^"\']*\1', 'src="%s"' % _rel, _tag, count=1)
                if re.search(r'</body>', updated, re.IGNORECASE):
                    updated = re.sub(r'</body>', lambda m: _tag + m.group(0), updated, count=1, flags=re.IGNORECASE)
                else:
                    updated = updated + _tag
            if manifest_link_str and not re.search(r'rel=["\']manifest["\']', updated, re.IGNORECASE) and re.search(r'</head>', updated, re.IGNORECASE):
                updated = re.sub(r'</head>', lambda m: manifest_link_str + m.group(0), updated, count=1, flags=re.IGNORECASE)
            if favicon_link_str and not re.search(r'rel=["\']icon["\']', updated, re.IGNORECASE) and re.search(r'</head>', updated, re.IGNORECASE):
                updated = re.sub(r'</head>', lambda m: favicon_link_str + m.group(0), updated, count=1, flags=re.IGNORECASE)
            if updated != content:
                with open(html_path, 'w', encoding='utf-8') as f:
                    f.write(updated)
                print('   - Updated ' + os.path.basename(html_path))
        except Exception as e:
            print('   ? Could not update ' + os.path.basename(html_path) + ': ' + str(e))

    print('? HTML files updated.')
if __name__ == "__main__":
    print(f"🚀 Starting PWA Build Script [v{VERSION}]...")
    offline_page_path = os.path.join(PROJECT_DIR, 'offline.html')
    if not os.path.exists(offline_page_path):
        with open(offline_page_path, 'w', encoding='utf-8') as f:
            f.write("<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"UTF-8\"><title>Offline</title></head><body><h1>You are offline.</h1></body></html>")
        print("✅ Created 'offline.html'.")

    favicon_entry = generate_favicon(SOURCE_LOGO_PATH, PROJECT_DIR)
    generated_icons, icon_metadata = generate_pwa_icons(SOURCE_LOGO_PATH, PROJECT_DIR)

    html_files = find_html_files(PROJECT_DIR)

    if html_files:
        # Order matters: every generated file must be written before it is
        # hashed, otherwise the precache revisions in sw.js are stale and the
        # browser keeps serving the old page from cache.
        create_pwa_register(PROJECT_DIR)
        update_html_files(html_files)
        create_manifest(PROJECT_DIR, icon_metadata, html_files)

        precache_list = build_precache_list(
            PROJECT_DIR,
            generated_icons + ([favicon_entry] if favicon_entry else []),
        )
        create_service_worker(PROJECT_DIR, precache_list)
        print(f"\n🎉 PWA setup is complete!")
    else:
        print("\n❌ Script stopped: No HTML files were found.")
