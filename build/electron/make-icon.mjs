/**
 * Renders the app icon from the same artwork used by the in-app PWA manifest
 * and produces icon.ico for the Windows executable. Best effort: if the image
 * toolchain is unavailable the build continues with electron-builder's default.
 */
import { writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));

const SVG = `<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0D5C45"/>
      <stop offset="100%" stop-color="#1A8C6A"/>
    </linearGradient>
  </defs>
  <rect width="512" height="512" rx="112" fill="url(#g)"/>
  <path d="M268 112a128 128 0 1 0 132 162 104 104 0 1 1-132-162z" fill="#FBBF24"/>
  <path d="M128 384h256v24H128zm28-24v-68c0-36 44-68 100-68s100 32 100 68v68H156z" fill="#FFFFFF" opacity="0.94"/>
</svg>`;

async function main() {
  let sharp;
  try {
    sharp = (await import('sharp')).default;
  } catch {
    console.warn('sharp not available - skipping Windows icon generation.');
    return;
  }

  const pngToIco = (await import('png-to-ico')).default;

  const sizes = [16, 24, 32, 48, 64, 128, 256];
  const pngs = [];
  for (const size of sizes) {
    pngs.push(await sharp(Buffer.from(SVG)).resize(size, size).png().toBuffer());
  }

  await writeFile(path.join(here, 'icon.png'), pngs[pngs.length - 1]);
  await writeFile(path.join(here, 'icon.ico'), await pngToIco(pngs));
  console.log('Generated icon.png (256x256) and icon.ico');
}

main().catch((err) => {
  console.warn(`Icon generation skipped: ${err.message}`);
});
