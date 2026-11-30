package com.rijalalfajr.app;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ContentValues;
import android.content.Intent;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.provider.MediaStore;
import android.util.Base64;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;
import android.webkit.DownloadListener;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

import androidx.webkit.WebViewAssetLoader;

import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

/**
 * Full-screen, fully offline wrapper for the Rijal al-Fajr single-page app.
 *
 * The page is served from the APK's own assets through WebViewAssetLoader on a
 * virtual https:// origin, which keeps IndexedDB / DOM storage / downloads
 * working exactly as they do in a browser while never touching the network.
 */
public class MainActivity extends Activity {

    private static final int FILE_CHOOSER_REQUEST = 4711;
    private static final String START_URL =
            "https://appassets.androidplatform.net/assets/www/index.html";

    /**
     * The page exports the certificate (data: URL) and the JSON backup (blob: URL)
     * by clicking a generated <a download> element. WebView does not reliably fire
     * onDownloadStart for those schemes, so the clicks are routed to the native
     * saver instead, which writes into the phone's Downloads folder.
     */
    private static final String DOWNLOAD_HOOK_JS =
            "(function(){"
                    + "if(window.__rijalDownloadHook){return;}"
                    + "window.__rijalDownloadHook=true;"
                    + "var click=HTMLAnchorElement.prototype.click;"
                    + "HTMLAnchorElement.prototype.click=function(){"
                    + "try{"
                    + "var href=this.getAttribute('href')||'';"
                    + "var name=this.getAttribute('download')||'rijal-al-fajr-download';"
                    + "if(href.indexOf('data:')===0){AndroidBridge.saveDataUrl(href,name);return;}"
                    + "if(href.indexOf('blob:')===0){"
                    + "fetch(href).then(function(r){return r.blob();}).then(function(b){"
                    + "var fr=new FileReader();fr.onload=function(){AndroidBridge.saveDataUrl(fr.result,name);};"
                    + "fr.readAsDataURL(b);});return;}"
                    + "}catch(e){}"
                    + "return click.apply(this,arguments);"
                    + "};"
                    + "})();";

    private WebView webView;
    private ValueCallback<Uri[]> pendingFileChooser;
    private WebViewAssetLoader assetLoader;

    @SuppressLint({"SetJavaScriptEnabled", "AddJavascriptInterface"})
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        requestWindowFeature(Window.FEATURE_NO_TITLE);
        getWindow().setFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN,
                WindowManager.LayoutParams.FLAG_FULLSCREEN);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        applyImmersiveMode();

        assetLoader = new WebViewAssetLoader.Builder()
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();

        webView = new WebView(this);
        webView.setBackgroundColor(0xFFF4F7F6);
        webView.setOverScrollMode(View.OVER_SCROLL_NEVER);

        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setDatabaseEnabled(true);
        // No file:// access is needed (everything is served from assets), but content://
        // access must stay on so the backup-import file picker can hand over the file.
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(true);
        settings.setMediaPlaybackRequiresUserGesture(false);
        settings.setCacheMode(WebSettings.LOAD_DEFAULT);
        settings.setSupportZoom(false);
        settings.setBuiltInZoomControls(false);
        settings.setDisplayZoomControls(false);
        settings.setUseWideViewPort(true);
        settings.setLoadWithOverviewMode(true);

        webView.addJavascriptInterface(new SaveBridge(), "AndroidBridge");

        webView.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return assetLoader.shouldInterceptRequest(request.getUrl());
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                view.evaluateJavascript(DOWNLOAD_HOOK_JS, null);
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                if (uri.getHost() != null
                        && uri.getHost().equals("appassets.androidplatform.net")) {
                    return false;
                }
                openExternally(uri);
                return true;
            }
        });

        webView.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView view,
                                             ValueCallback<Uri[]> callback,
                                             FileChooserParams params) {
                if (pendingFileChooser != null) {
                    pendingFileChooser.onReceiveValue(null);
                }
                pendingFileChooser = callback;
                try {
                    startActivityForResult(params.createIntent(), FILE_CHOOSER_REQUEST);
                    return true;
                } catch (Exception e) {
                    pendingFileChooser = null;
                    return false;
                }
            }
        });

        // Backup export (blob:) and certificate image (data:) downloads.
        webView.setDownloadListener(new DownloadListener() {
            @Override
            public void onDownloadStart(String url, String userAgent, String contentDisposition,
                                        String mimeType, long contentLength) {
                String fileName = fileNameFromDisposition(contentDisposition, mimeType);
                if (url != null && url.startsWith("data:")) {
                    saveDataUrl(url, fileName);
                } else if (url != null && url.startsWith("blob:")) {
                    String script = "(async function(){try{"
                            + "var r=await fetch(" + jsString(url) + ");"
                            + "var b=await r.blob();"
                            + "var fr=new FileReader();"
                            + "fr.onload=function(){AndroidBridge.saveDataUrl(fr.result,"
                            + jsString(fileName) + ");};"
                            + "fr.readAsDataURL(b);"
                            + "}catch(e){AndroidBridge.toast('Could not save the file');}})();";
                    webView.evaluateJavascript(script, null);
                } else if (url != null) {
                    openExternally(Uri.parse(url));
                }
            }
        });

        setContentView(webView);
        webView.loadUrl(START_URL);
    }

    @Override
    protected void onResume() {
        super.onResume();
        applyImmersiveMode();
        if (webView != null) {
            webView.onResume();
        }
    }

    @Override
    protected void onPause() {
        if (webView != null) {
            webView.onPause();
        }
        super.onPause();
    }

    @Override
    public void onBackPressed() {
        if (webView != null) {
            webView.evaluateJavascript(
                    "(function(){return window.__rijalHandleBack ? String(window.__rijalHandleBack()) : 'false';})()",
                    value -> {
                        if (!"\"true\"".equals(value) && !"true".equals(value)) {
                            MainActivity.super.onBackPressed();
                        }
                    });
            return;
        }
        super.onBackPressed();
    }

    @Override
    protected void onDestroy() {
        if (webView != null) {
            webView.destroy();
            webView = null;
        }
        super.onDestroy();
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) {
            applyImmersiveMode();
        }
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        if (requestCode == FILE_CHOOSER_REQUEST) {
            if (pendingFileChooser != null) {
                pendingFileChooser.onReceiveValue(
                        WebChromeClient.FileChooserParams.parseResult(resultCode, data));
                pendingFileChooser = null;
            }
            return;
        }
        super.onActivityResult(requestCode, resultCode, data);
    }

    private void applyImmersiveMode() {
        View decor = getWindow().getDecorView();
        decor.setSystemUiVisibility(
                View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                        | View.SYSTEM_UI_FLAG_FULLSCREEN
                        | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                        | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                        | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                        | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    private void openExternally(Uri uri) {
        try {
            Intent intent = new Intent(Intent.ACTION_VIEW, uri);
            intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            startActivity(intent);
        } catch (Exception ignored) {
            // No mail/WhatsApp/browser installed: nothing sensible to do.
        }
    }

    private void saveDataUrl(String dataUrl, String suggestedName) {
        try {
            if (dataUrl == null || !dataUrl.startsWith("data:")) {
                return;
            }
            int comma = dataUrl.indexOf(',');
            if (comma < 0) {
                return;
            }
            String meta = dataUrl.substring(5, comma);
            String payload = dataUrl.substring(comma + 1);
            boolean isBase64 = meta.toLowerCase(Locale.US).contains("base64");
            String mime = meta.split(";")[0];
            if (mime.isEmpty()) {
                mime = "application/octet-stream";
            }

            byte[] bytes = isBase64
                    ? Base64.decode(payload, Base64.DEFAULT)
                    : Uri.decode(payload).getBytes(StandardCharsets.UTF_8);

            String fileName = sanitizeName(suggestedName, mime);
            String location = writeToDisk(fileName, mime, bytes);
            if (location != null) {
                toast("Saved to " + location);
            }
        } catch (Exception e) {
            toast("Could not save the file");
        }
    }

    /** Writes to the public Downloads folder on Android 10+, app folder before that. */
    private String writeToDisk(String fileName, String mime, byte[] bytes) throws Exception {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            ContentValues values = new ContentValues();
            values.put(MediaStore.MediaColumns.DISPLAY_NAME, fileName);
            values.put(MediaStore.MediaColumns.MIME_TYPE, mime);
            values.put(MediaStore.MediaColumns.RELATIVE_PATH,
                    Environment.DIRECTORY_DOWNLOADS + "/Rijal al-Fajr");
            values.put(MediaStore.MediaColumns.IS_PENDING, 1);

            Uri item = getContentResolver()
                    .insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, values);
            if (item == null) {
                throw new Exception("Could not create download entry");
            }
            try (OutputStream out = getContentResolver().openOutputStream(item)) {
                if (out == null) {
                    throw new Exception("Could not open download stream");
                }
                out.write(bytes);
            }
            values.clear();
            values.put(MediaStore.MediaColumns.IS_PENDING, 0);
            getContentResolver().update(item, values, null, null);
            return "Downloads/Rijal al-Fajr/" + fileName;
        }

        File dir = getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS);
        if (dir == null) {
            dir = new File(getFilesDir(), "downloads");
        }
        if (!dir.exists() && !dir.mkdirs()) {
            throw new Exception("Could not create folder");
        }
        File target = new File(dir, fileName);
        try (FileOutputStream out = new FileOutputStream(target)) {
            out.write(bytes);
        }
        return target.getAbsolutePath();
    }

    private String sanitizeName(String suggestedName, String mime) {
        String name = suggestedName == null ? "" : suggestedName.trim();
        name = name.replaceAll("[\\\\/:*?\"<>|\\r\\n]", "-");
        String fallback = "rijal-al-fajr-"
                + new SimpleDateFormat("yyyy-MM-dd-HHmm", Locale.US).format(new Date());
        if (name.isEmpty()) {
            name = fallback;
        }
        if (!name.contains(".")) {
            name = name + extensionFor(mime);
        }
        return name;
    }

    private static String extensionFor(String mime) {
        if (mime == null) {
            return ".bin";
        }
        switch (mime) {
            case "image/png":
                return ".png";
            case "application/json":
                return ".json";
            case "text/plain":
                return ".txt";
            default:
                return ".bin";
        }
    }

    private static String fileNameFromDisposition(String contentDisposition, String mime) {
        if (contentDisposition != null) {
            String[] parts = contentDisposition.split(";");
            for (String part : parts) {
                String trimmed = part.trim();
                if (trimmed.toLowerCase(Locale.US).startsWith("filename=")) {
                    String value = trimmed.substring("filename=".length()).trim();
                    value = value.replace("\"", "");
                    int slash = value.lastIndexOf('/');
                    int backslash = value.lastIndexOf('\\');
                    int cut = Math.max(slash, backslash);
                    return cut >= 0 ? value.substring(cut + 1) : value;
                }
            }
        }
        if (mime != null && mime.contains("png")) {
            return "rijal-al-fajr.png";
        }
        if (mime != null && mime.contains("json")) {
            return "rijal-al-fajr-backup.json";
        }
        return "rijal-al-fajr-download";
    }

    private static String jsString(String value) {
        String escaped = value == null ? "" : value
                .replace("\\", "\\\\")
                .replace("'", "\\'")
                .replace("\r", "")
                .replace("\n", "");
        return "'" + escaped + "'";
    }

    private void toast(String message) {
        runOnUiThread(() -> Toast.makeText(MainActivity.this, message, Toast.LENGTH_LONG).show());
    }

    /** Exposed to the page as window.AndroidBridge. */
    private class SaveBridge {
        @JavascriptInterface
        public void saveDataUrl(String dataUrl, String fileName) {
            runOnUiThread(() -> MainActivity.this.saveDataUrl(dataUrl, fileName));
        }

        @JavascriptInterface
        public void toast(String message) {
            MainActivity.this.toast(message);
        }
    }
}
