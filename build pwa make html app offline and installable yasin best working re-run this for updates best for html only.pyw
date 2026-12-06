import os
import sys
import json
import re
import time
import html
import hashlib
from PIL import Image, ImageDraw

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
FALLBACK_LOGO_PATH = r"C:\Users\Yasin\Downloads\Yasin Soft\logo.png"
DEFAULT_APP_NAME = "Rijal al-Fajr — رجال الفجر"
DEFAULT_SHORT_NAME = "Rijal al-Fajr"
DEFAULT_DESCRIPTION = "Mobile-first Islamic community PWA to wake up for Fajr together with friends, family, and children."
DEFAULT_BACKGROUND_COLOR = "#F4F7F6"
DEFAULT_THEME_COLOR = "#0F6B50"
DEFAULT_VERSION = "1.0.0"

EXCLUDED_DIRS = {
    "build",
    "dist",
    "release",
    "release-assets",
    "node_modules",
    "__pycache__",
}

ALLOWED_ASSET_EXTS = {
    ".html",
    ".htm",
    ".css",
    ".js",
    ".mjs",
    ".json",
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".svg",
    ".ico",
    ".woff",
    ".woff2",
    ".ttf",
    ".mp3",
    ".wav",
    ".ogg",
}

SKIP_FILES = {
    "sw.js",
    "version.json",
    "manifest.json",
    "pwa-register.js",
    "offline.html",
}

LANCZOS = getattr(getattr(Image, "Resampling", Image), "LANCZOS", Image.BICUBIC)


def get_file_hash(path):
    hasher = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def resolve_logo_source(project_dir):
    candidates = [
        os.path.join(project_dir, "logo.png"),
        os.path.join(project_dir, "logo.jpg"),
        os.path.join(project_dir, "logo.webp"),
        os.path.join(project_dir, "icon-512.png"),
        FALLBACK_LOGO_PATH,
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            return path
    generated_logo = os.path.join(project_dir, "logo.png")
    img = Image.new("RGBA", (512, 512), (15, 107, 80, 255))
    draw = ImageDraw.Draw(img)
    draw.ellipse((120, 80, 340, 300), fill=(251, 191, 36, 255))
    draw.ellipse((165, 65, 360, 260), fill=(15, 107, 80, 255))
    draw.pieslice((140, 260, 372, 460), 180, 360, fill=(255, 255, 255, 255))
    draw.rectangle((110, 360, 402, 415), fill=(255, 255, 255, 255))
    img.save(generated_logo, "PNG")
    return generated_logo


def generate_favicon(source_path, output_dir):
    favicon_path = os.path.join(output_dir, "favicon.ico")
    with Image.open(source_path) as logo:
        logo = logo.convert("RGBA")
        logo.thumbnail((64, 64), LANCZOS)
        logo.save(favicon_path, format="ICO", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    return {"url": "./favicon.ico", "revision": get_file_hash(favicon_path)}


def generate_pwa_icons(source_path, output_dir):
    icon_sizes = [72, 96, 128, 144, 152, 192, 384, 512]
    generated_icons = []
    icon_metadata = []
    with Image.open(source_path) as logo:
        logo = logo.convert("RGBA")
        for size in icon_sizes:
            filename = f"icon-{size}.png"
            output_path = os.path.join(output_dir, filename)
            canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
            logo_copy = logo.copy()
            logo_copy.thumbnail((size, size), LANCZOS)
            left = (size - logo_copy.width) // 2
            top = (size - logo_copy.height) // 2
            canvas.paste(logo_copy, (left, top))
            canvas.save(output_path, "PNG")
            generated_icons.append({"url": f"./{filename}", "revision": get_file_hash(output_path)})
            entry = {"src": f"./{filename}", "sizes": f"{size}x{size}", "type": "image/png"}
            entry["purpose"] = "any maskable" if size in (192, 512) else "any"
            icon_metadata.append(entry)
    return generated_icons, icon_metadata


def extract_html_metadata(html_path):
    meta = {
        "name": DEFAULT_APP_NAME,
        "short_name": DEFAULT_SHORT_NAME,
        "description": DEFAULT_DESCRIPTION,
        "theme_color": DEFAULT_THEME_COLOR,
        "background_color": DEFAULT_BACKGROUND_COLOR,
    }
    try:
        with open(html_path, "r", encoding="utf-8", errors="ignore") as f:
            raw = f.read()
        title_m = re.search(r"<title[^>]*>(.*?)</title>", raw, re.IGNORECASE | re.DOTALL)
        if title_m:
            title_val = html.unescape(re.sub(r"\s+", " ", title_m.group(1)).strip())
            if title_val:
                meta["name"] = title_val
        short_m = re.search(
            r'<meta[^>]+name=["\']apple-mobile-web-app-title["\'][^>]+content=["\']([^"\']+)["\']',
            raw,
            re.IGNORECASE,
        )
        if short_m and short_m.group(1).strip():
            meta["short_name"] = html.unescape(short_m.group(1).strip())
        elif "—" in meta["name"]:
            meta["short_name"] = meta["name"].split("—")[0].strip()
        desc_m = re.search(
            r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']+)["\']',
            raw,
            re.IGNORECASE,
        )
        if desc_m and desc_m.group(1).strip():
            meta["description"] = html.unescape(desc_m.group(1).strip())
        theme_m = re.search(
            r'<meta[^>]+name=["\']theme-color["\'][^>]+content=["\'](#[0-9a-fA-F]{3,8})["\']',
            raw,
            re.IGNORECASE,
        )
        if theme_m:
            meta["theme_color"] = theme_m.group(1).strip()
    except Exception:
        pass
    return meta


def discover_assets(project_dir, priority_entries):
    precache_map = {entry["url"]: entry for entry in priority_entries if entry}
    html_files = []

    for root, dirs, files in os.walk(project_dir):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in EXCLUDED_DIRS]
        for file in sorted(files):
            if file in SKIP_FILES:
                continue
            if re.search(r"_\d{2}_\d{2}_[AP]M\d*\.(png|jpg|jpeg)$", file, re.IGNORECASE):
                continue
            ext = os.path.splitext(file)[1].lower()
            if ext not in ALLOWED_ASSET_EXTS:
                continue
            file_path = os.path.join(root, file)
            rel_path = os.path.relpath(file_path, project_dir).replace("\\", "/")
            if rel_path.startswith("build/") or rel_path.startswith("dist/"):
                continue
            url = f"./{rel_path}"
            if ext in (".html", ".htm"):
                html_files.append(file_path)
            if url not in precache_map:
                precache_map[url] = {"url": url, "revision": get_file_hash(file_path)}

    return list(precache_map.values()), html_files


def pick_start_html(project_dir, html_files):
    for f in html_files:
        if os.path.basename(f).lower() == "index.html":
            return f
    return html_files[0]


def read_base_version(project_dir):
    version_file = os.path.join(project_dir, "version.txt")
    if os.path.isfile(version_file):
        try:
            with open(version_file, "r", encoding="utf-8", errors="ignore") as f:
                val = f.read().strip()
                if val:
                    return val
        except Exception:
            pass
    return DEFAULT_VERSION


def create_manifest(output_dir, icon_metadata, start_html_path):
    rel_start = os.path.relpath(start_html_path, output_dir).replace("\\", "/")
    meta = extract_html_metadata(start_html_path)
    manifest = {
        "name": meta["name"],
        "short_name": meta["short_name"],
        "description": meta["description"],
        "start_url": f"./{rel_start}",
        "scope": "./",
        "display": "standalone",
        "orientation": "portrait-primary",
        "background_color": meta["background_color"],
        "theme_color": meta["theme_color"],
        "icons": icon_metadata,
    }
    manifest_path = os.path.join(output_dir, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    return manifest, manifest_path


def build_bundle_hash(precache_list):
    h = hashlib.md5()
    for item in sorted(precache_list, key=lambda x: x["url"]):
        h.update(f"{item['url']}:{item['revision']}\n".encode("utf-8"))
    return h.hexdigest()[:10]


def create_service_worker(output_dir, precache_list, start_rel_url, cache_slug, bundle_hash):
    cache_name = f"{cache_slug}-{bundle_hash}"
    urls = ["./"]
    for item in precache_list:
        if item["url"] not in urls:
            urls.append(item["url"])
    if "./manifest.json" not in urls:
        urls.append("./manifest.json")

    sw_code = f"""const CACHE = '{cache_name}';
const OFFLINE_URL = '{start_rel_url}';
const ASSETS = {json.dumps(urls, indent=2)};
const CDN_ASSETS = [
  "https://cdn.tailwindcss.com/3.4.17",
  "https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js",
  "https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js",
  "https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.3/dist/confetti.browser.min.js",
  "https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Inter:wght@400;500;600;700;800&family=Noto+Nastaliq+Urdu:wght@400;600;700&display=swap"
];
const CACHEABLE_CDN_HOSTS = new Set([
  'cdn.tailwindcss.com',
  'cdn.jsdelivr.net',
  'unpkg.com',
  'fonts.googleapis.com',
  'fonts.gstatic.com'
]);

self.addEventListener('install', (event) => {{
  event.waitUntil(
    caches.open(CACHE).then(async (cache) => {{
      await Promise.allSettled(ASSETS.map((url) => cache.add(url)));
      await Promise.allSettled(CDN_ASSETS.map((url) => cache.add(url)));
    }}).then(() => self.skipWaiting()).catch(() => {{}})
  );
}});

self.addEventListener('activate', (event) => {{
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
}});

self.addEventListener('message', (event) => {{
  if (event.data && event.data.type === 'SKIP_WAITING') {{
    self.skipWaiting();
  }}
}});

self.addEventListener('fetch', (event) => {{
  if (event.request.method !== 'GET') return;
  const reqUrl = new URL(event.request.url);
  const isSameOrigin = reqUrl.origin === self.location.origin;
  const isCdnAsset = !isSameOrigin && CACHEABLE_CDN_HOSTS.has(reqUrl.hostname);
  if (!isSameOrigin && !isCdnAsset) return;

  if (event.request.mode === 'navigate' && isSameOrigin) {{
    event.respondWith(
      caches.match(event.request, {{ ignoreSearch: true }}).then((cached) => {{
        const fallbackMatch = cached ? Promise.resolve(cached) : caches.match(OFFLINE_URL);
        return fallbackMatch.then((hit) => {{
          const networkFetch = fetch(event.request)
            .then((res) => {{
              if (res && res.ok) {{
                const copy = res.clone();
                caches.open(CACHE).then((c) => c.put(OFFLINE_URL, copy)).catch(() => {{}});
              }}
              return res;
            }})
            .catch(() => hit);
          if (hit) {{
            event.waitUntil(networkFetch.catch(() => {{}}));
            return hit;
          }}
          return networkFetch;
        }});
      }})
    );
    return;
  }}

  event.respondWith(
    caches.match(event.request).then((cached) => {{
      if (cached) {{
        if (isSameOrigin) {{
          event.waitUntil(
            fetch(event.request)
              .then((res) => {{
                if (res && res.ok) {{
                  const copy = res.clone();
                  return caches.open(CACHE).then((c) => c.put(event.request, copy));
                }}
              }})
              .catch(() => {{}})
          );
        }}
        return cached;
      }}
      return fetch(event.request)
        .then((res) => {{
          if (res && (res.ok || res.type === 'opaque')) {{
            const copy = res.clone();
            caches.open(CACHE).then((c) => c.put(event.request, copy)).catch(() => {{}});
          }}
          return res;
        }})
        .catch(() => cached);
    }})
  );
}});
"""
    with open(os.path.join(output_dir, "sw.js"), "w", encoding="utf-8") as f:
        f.write(sw_code)
    return cache_name


def ensure_html_pwa_ready(html_files):
    updated_files = []
    skipped_files = []
    for html_path in html_files:
        with open(html_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        if "navigator.serviceWorker" in content or "initPWA" in content:
            skipped_files.append(os.path.basename(html_path))
            continue

        modified = content
        if not re.search(r'<link[^>]+rel=["\']manifest["\']', modified, re.IGNORECASE):
            modified = re.sub(
                r"</head>",
                '  <link rel="manifest" href="./manifest.json" />\n</head>',
                modified,
                count=1,
                flags=re.IGNORECASE,
            )
        if not re.search(r'<link[^>]+rel=["\']icon["\']', modified, re.IGNORECASE):
            modified = re.sub(
                r"</head>",
                '  <link rel="icon" type="image/x-icon" href="./favicon.ico" />\n</head>',
                modified,
                count=1,
                flags=re.IGNORECASE,
            )

        reg_snippet = (
            "  <script>\n"
            "    if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) {\n"
            "      window.addEventListener('load', () => {\n"
            "        navigator.serviceWorker.register('./sw.js').then((reg) => reg.update().catch(() => {})).catch(() => {});\n"
            "      });\n"
            "    }\n"
            "  </script>\n"
            "</body>"
        )
        modified = re.sub(r"</body>", reg_snippet, modified, count=1, flags=re.IGNORECASE)

        if modified != content:
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(modified)
            updated_files.append(os.path.basename(html_path))

    return updated_files, skipped_files


def create_version_file(output_dir, base_version, bundle_hash, cache_name, asset_count):
    version_data = {
        "version": f"{base_version}.{int(time.time())}",
        "hash": bundle_hash,
        "cache": cache_name,
        "assets": asset_count,
        "updatedAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    with open(os.path.join(output_dir, "version.json"), "w", encoding="utf-8") as f:
        json.dump(version_data, f, indent=2)
    return version_data


def show_popup(title, message, is_error=False):
    if "--no-gui" in sys.argv:
        print(f"{title}\n{message}")
        return
    try:
        import tkinter as tk
        from tkinter import messagebox

        root = tk.Tk()
        root.withdraw()
        root.attributes("-topmost", True)
        if is_error:
            messagebox.showerror(title, message)
        else:
            messagebox.showinfo(title, message)
        root.destroy()
    except Exception:
        print(f"{title}\n{message}")


def run_build():
    logo_path = resolve_logo_source(PROJECT_DIR)
    favicon_entry = generate_favicon(logo_path, PROJECT_DIR)
    generated_icons, icon_metadata = generate_pwa_icons(logo_path, PROJECT_DIR)
    precache_list, html_files = discover_assets(PROJECT_DIR, generated_icons + [favicon_entry])

    if not html_files:
        raise RuntimeError("No HTML files found in the project folder.")

    start_html = pick_start_html(PROJECT_DIR, html_files)
    start_rel_url = "./" + os.path.relpath(start_html, PROJECT_DIR).replace("\\", "/")
    manifest, _ = create_manifest(PROJECT_DIR, icon_metadata, start_html)

    updated_htmls, preserved_htmls = ensure_html_pwa_ready(html_files)
    precache_list, html_files = discover_assets(PROJECT_DIR, generated_icons + [favicon_entry])
    manifest_hash = get_file_hash(os.path.join(PROJECT_DIR, "manifest.json"))
    precache_list.append({"url": "./manifest.json", "revision": manifest_hash})

    bundle_hash = build_bundle_hash(precache_list)
    slug = re.sub(r"[^a-z0-9]+", "-", manifest["short_name"].lower()).strip("-") or "pwa-app"
    cache_name = create_service_worker(PROJECT_DIR, precache_list, start_rel_url, slug, bundle_hash)
    base_version = read_base_version(PROJECT_DIR)
    version_data = create_version_file(PROJECT_DIR, base_version, bundle_hash, cache_name, len(precache_list))

    summary_lines = [
        f"App: {manifest['short_name']}",
        f"Logo: {os.path.basename(logo_path)}",
        f"Generated: favicon.ico, 8 PNG icons, manifest.json, sw.js, version.json",
        f"Precached Assets: {len(precache_list)} local files",
        f"SW Cache Version: {cache_name}",
        f"Build Version: {version_data['version']}",
    ]
    if preserved_htmls:
        summary_lines.append(f"HTML Preserved (built-in PWA engine): {', '.join(preserved_htmls)}")
    if updated_htmls:
        summary_lines.append(f"HTML Updated: {', '.join(updated_htmls)}")
    summary_lines.append("\nRe-run this script anytime you update your HTML or logo.")
    return "\n".join(summary_lines)


if __name__ == "__main__":
    try:
        summary = run_build()
        show_popup("PWA Builder — Success", summary, is_error=False)
    except Exception as exc:
        show_popup("PWA Builder — Error", str(exc), is_error=True)
        sys.exit(1)
