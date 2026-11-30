#!/usr/bin/env node
/**
 * Builds a fully self-contained, offline copy of the app into dist/www.
 *
 * The app (index.html) normally loads Tailwind, Chart.js, Lucide, canvas-confetti
 * and Google Fonts from public CDNs. That works in a browser but would break in
 * an APK / EXE with no internet. This script:
 *
 *   1. downloads every third-party asset at pinned versions,
 *   2. rewrites Google Fonts CSS so the woff2 files point at local copies,
 *   3. emits dist/www/index.html with only relative, local references.
 *
 * It fails loudly if the expected CDN tags are no longer present in index.html,
 * so a build can never silently ship something that needs the network.
 */
import { mkdir, readFile, writeFile, rm } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(scriptDir, '..', '..');
const DIST = path.join(ROOT, 'dist');
const WWW = path.join(DIST, 'www');

const UA =
  'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36';

const VENDOR_ASSETS = [
  { url: 'https://cdn.tailwindcss.com/3.4.17', file: 'vendor/tailwind.js' },
  {
    url: 'https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js',
    file: 'vendor/chart.umd.min.js',
  },
  {
    url: 'https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js',
    file: 'vendor/lucide.min.js',
  },
  {
    url: 'https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.3/dist/confetti.browser.min.js',
    file: 'vendor/confetti.browser.min.js',
  },
];

const FONT_CSS_URL =
  'https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Inter:wght@400;500;600;700;800&family=Noto+Nastaliq+Urdu:wght@400;600;700&display=swap';

async function download(url, { asText = false } = {}) {
  let lastError;
  for (let attempt = 1; attempt <= 4; attempt++) {
    try {
      const res = await fetch(url, { headers: { 'User-Agent': UA }, redirect: 'follow' });
      if (!res.ok) throw new Error(`HTTP ${res.status} ${res.statusText}`);
      const buf = Buffer.from(await res.arrayBuffer());
      if (buf.length < 32) throw new Error(`response too small (${buf.length} bytes)`);
      return asText ? buf.toString('utf8') : buf;
    } catch (err) {
      lastError = err;
      console.warn(`  ! attempt ${attempt} failed for ${url}: ${err.message}`);
      await new Promise((r) => setTimeout(r, 1200 * attempt));
    }
  }
  throw new Error(`Could not download ${url}: ${lastError?.message}`);
}

async function writeOut(relativePath, contents) {
  const target = path.join(WWW, relativePath);
  await mkdir(path.dirname(target), { recursive: true });
  await writeFile(target, contents);
  const size = Buffer.isBuffer(contents) ? contents.length : Buffer.byteLength(contents);
  console.log(`  + ${relativePath} (${(size / 1024).toFixed(1)} kB)`);
}

/** Pull the Google Fonts stylesheet and localise every font file it references. */
async function bundleFonts() {
  console.log('Bundling fonts...');
  const css = await download(FONT_CSS_URL, { asText: true });

  const fontUrls = [...new Set(css.match(/https:\/\/fonts\.gstatic\.com\/[^)"']+/g) || [])];
  if (fontUrls.length === 0) {
    throw new Error('Google Fonts CSS contained no font files; the stylesheet format changed.');
  }

  const localByName = new Map();
  for (const fontUrl of fontUrls) {
    const fileName = path.basename(new URL(fontUrl).pathname);
    localByName.set(fontUrl, fileName);
    await writeOut(`fonts/${fileName}`, await download(fontUrl));
  }

  let localCss = css;
  for (const [remote, local] of localByName) {
    localCss = localCss.split(remote).join(`./${local}`);
  }
  await writeOut('fonts/fonts.css', localCss);
  console.log(`  bundled ${localByName.size} font files`);
}

/** Copy assets that live in the repo itself (currently just index.html). */
async function bundleApp() {
  let html = await readFile(path.join(ROOT, 'index.html'), 'utf8');

  const replacements = [
    {
      from: /[ \t]*<link rel="preconnect" href="https:\/\/fonts\.googleapis\.com" \/>\r?\n[ \t]*<link rel="preconnect" href="https:\/\/fonts\.gstatic\.com" crossorigin \/>\r?\n[ \t]*<link href="https:\/\/fonts\.googleapis\.com\/css2\?[^"]*" rel="stylesheet" \/>/,
      to: '  <link rel="stylesheet" href="fonts/fonts.css" />',
      label: 'Google Fonts <link> tags',
    },
    {
      from: /<script src="https:\/\/cdn\.tailwindcss\.com[^"]*"><\/script>/,
      to: '<script src="vendor/tailwind.js"></script>',
      label: 'Tailwind CDN script',
    },
    {
      from: /<script src="https:\/\/cdn\.jsdelivr\.net\/npm\/chart\.js[^"]*"><\/script>/,
      to: '<script src="vendor/chart.umd.min.js"></script>',
      label: 'Chart.js CDN script',
    },
    {
      from: /<script src="https:\/\/unpkg\.com\/lucide[^"]*"><\/script>/,
      to: '<script src="vendor/lucide.min.js"></script>',
      label: 'Lucide CDN script',
    },
    {
      from: /<script src="https:\/\/cdn\.jsdelivr\.net\/npm\/canvas-confetti[^"]*"><\/script>/,
      to: '<script src="vendor/confetti.browser.min.js"></script>',
      label: 'canvas-confetti CDN script',
    },
  ];

  for (const { from, to, label } of replacements) {
    if (!from.test(html)) {
      throw new Error(
        `Could not find the expected ${label} in index.html. ` +
          'The offline build would still need the network, so the build is being stopped.',
      );
    }
    html = html.replace(from, to);
  }

  // The page registers a service worker only when hosted over HTTPS. In the packaged
  // APK/EXE everything is already local, and a sw.js that is not shipped would just
  // log a 404, so the registration is dropped from the bundled build.
  const swRegistration = /navigator\.serviceWorker\.register\([^)]*\)\.catch\(\(\) => \{\}\);/;
  if (swRegistration.test(html)) {
    html = html.replace(
      swRegistration,
      '/* bundled offline build: no service worker needed */',
    );
    console.log('  removed the service worker registration (not needed offline)');
  }

  if (/<script src="https?:/.test(html) || /<link[^>]+href="https?:/.test(html)) {
    const remaining = html.match(/<(script src|link[^>]+href)="https?:[^"]*"/g);
    throw new Error(
      `index.html still references remote resources after bundling: ${remaining?.join(', ')}`,
    );
  }

  html = html.replace('</head>', '  <script>window.__RIJAL_PACKAGED__ = true;</script>\n</head>');

  await writeFile(path.join(WWW, 'index.html'), html);
  console.log(`  + index.html (${(Buffer.byteLength(html) / 1024).toFixed(1)} kB, offline)`);
}

async function main() {
  console.log(`Bundling offline web app into ${path.relative(ROOT, WWW)}`);
  await rm(DIST, { recursive: true, force: true });
  await mkdir(WWW, { recursive: true });

  console.log('Downloading vendor libraries...');
  for (const asset of VENDOR_ASSETS) {
    await writeOut(asset.file, await download(asset.url));
  }

  await bundleFonts();

  console.log('Rewriting index.html...');
  await bundleApp();

  const info = {
    builtAt: new Date().toISOString(),
    version: process.env.APP_VERSION || 'dev',
    commit: process.env.GITHUB_SHA || null,
    offline: true,
  };
  await writeFile(path.join(WWW, 'build-info.json'), JSON.stringify(info, null, 2));

  console.log('Offline web bundle ready.');
}

main().catch((err) => {
  console.error(`\nOffline bundle failed: ${err.message}`);
  process.exit(1);
});
