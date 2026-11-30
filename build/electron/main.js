'use strict';

const { app, BrowserWindow, Menu, net, protocol, shell } = require('electron');
const path = require('node:path');
const { pathToFileURL } = require('node:url');

const APP_SCHEME = 'app';
const APP_URL = 'app://rijal/index.html';
const WEB_ROOT = path.join(__dirname, 'www');
const WEB_ROOT_PREFIX = WEB_ROOT.endsWith(path.sep) ? WEB_ROOT : WEB_ROOT + path.sep;

// A real, secure origin instead of file:// so IndexedDB (the app's database),
// DOM storage and downloads behave exactly as they do in a browser.
protocol.registerSchemesAsPrivileged([
  {
    scheme: APP_SCHEME,
    privileges: {
      standard: true,
      secure: true,
      supportFetchAPI: true,
      corsEnabled: true,
      streams: true,
    },
  },
]);

if (!app.requestSingleInstanceLock()) {
  app.quit();
}

function serveBundledFile(request) {
  let relativePath = '/index.html';
  try {
    const { pathname } = new URL(request.url);
    relativePath = pathname === '/' || pathname === '' ? '/index.html' : pathname;
  } catch {
    return new Response('Bad request', { status: 400 });
  }

  const filePath = path.normalize(path.join(WEB_ROOT, decodeURIComponent(relativePath)));
  if (filePath !== WEB_ROOT && !filePath.startsWith(WEB_ROOT_PREFIX)) {
    return new Response('Not found', { status: 404 });
  }

  return net.fetch(pathToFileURL(filePath).toString()).catch(
    () => new Response('Not found', { status: 404 }),
  );
}

function createWindow() {
  const win = new BrowserWindow({
    width: 1180,
    height: 840,
    minWidth: 360,
    minHeight: 520,
    backgroundColor: '#F4F7F6',
    title: 'Rijal al-Fajr — رجال الفجر',
    autoHideMenuBar: true,
    show: false,
    webPreferences: {
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true,
      spellcheck: false,
      backgroundThrottling: false,
    },
  });

  win.setMenuBarVisibility(false);
  Menu.setApplicationMenu(null);

  win.once('ready-to-show', () => win.show());
  win.loadURL(APP_URL);

  // F11 toggles true full screen; Esc leaves it (Electron does this natively).
  win.webContents.on('before-input-event', (event, input) => {
    if (input.type === 'keyDown' && input.key === 'F11') {
      win.setFullScreen(!win.isFullScreen());
      event.preventDefault();
    }
  });

  // The app is entirely local: anything with an external URL goes to the browser.
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (/^(https?|tel|sms|mailto):/i.test(url)) shell.openExternal(url);
    return { action: 'deny' };
  });

  win.webContents.on('will-navigate', (event, url) => {
    if (!url.startsWith(`${APP_SCHEME}://`)) {
      event.preventDefault();
      if (/^(https?|tel|sms|mailto):/i.test(url)) shell.openExternal(url);
    }
  });

  return win;
}

app.on('second-instance', () => {
  const [win] = BrowserWindow.getAllWindows();
  if (win) {
    if (win.isMinimized()) win.restore();
    win.focus();
  }
});

app.whenReady().then(() => {
  protocol.handle(APP_SCHEME, serveBundledFile);
  createWindow();
  app.on('activate', () => {
    if (BrowserWindow.getAllWindows().length === 0) createWindow();
  });
});

app.on('window-all-closed', () => {
  app.quit();
});
