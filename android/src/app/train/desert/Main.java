package app.train.desert;

import android.app.Activity;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.KeyEvent;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.security.MessageDigest;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Map;
import org.json.JSONArray;
import org.json.JSONObject;

/**
 * Shows the game full screen. The game files travel inside the app, so it also runs without a connection.
 * An update downloads only the files that changed, checks each one against its SHA-256 and then switches over in one step.
 */
public class Main extends Activity {
    static final String HOST = "nawafz2011-blip.github.io", BASE = "https://" + HOST + "/train/";
    static final int SHELL = 1;
    private WebView web;
    private SharedPreferences prefs;
    private volatile File live;
    private volatile boolean busy;
    private long backAt;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        prefs = getSharedPreferences("train", MODE_PRIVATE);
        pickLive();
        open();
    }

    /** A downloaded version counts only while it is newer than the one packed in the app. */
    private void pickLive() {
        live = null;
        long v = prefs.getLong("v", 0);
        File d = new File(getFilesDir(), "v" + v);
        try {
            long packed = new JSONObject(new String(all(getAssets().open("www/version.json")), "UTF-8")).getLong("v");
            if (v > packed && new File(d, "version.json").isFile()) live = d;
        } catch (Exception e) { /* start from the packed files */ }
        File[] old = getFilesDir().listFiles();
        if (old != null) for (File f : old) if (f.isDirectory() && f.getName().matches("v\\d+|next") && !f.equals(live)) wipe(f);
    }

    private void open() {
        web = new WebView(this);
        web.setBackgroundColor(0xff0b0d10);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setTextZoom(100);
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.addJavascriptInterface(new Bridge(), "TrainApp");
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView w, WebResourceRequest r) {
                return serve(r.getUrl());
            }
            @Override public boolean shouldOverrideUrlLoading(WebView w, WebResourceRequest r) {
                if (r.getUrl().toString().startsWith(BASE)) return false;
                outside(r.getUrl());
                return true;
            }
            @Override public boolean onRenderProcessGone(WebView w, RenderProcessGoneDetail d) {
                recreate();
                return true;
            }
        });
        setContentView(web);
        full();
        web.loadUrl(BASE);
    }

    private WebResourceResponse serve(Uri u) {
        if (!HOST.equals(u.getHost()) || u.getPath() == null || !u.getPath().startsWith("/train/")) return null;
        String p = u.getPath().substring(7);
        if (p.isEmpty()) p = "index.html";
        if (p.equals("version.json")) return null;               // always asked from the site
        try {
            if (!safe(p)) throw new IOException(p);
            Map<String, String> h = new HashMap<>();
            h.put("Cache-Control", "no-store");
            return new WebResourceResponse(mime(p), p.matches(".*\\.(html|js|json)") ? "utf-8" : null, 200, "OK", h, file(live, p));
        } catch (IOException e) {
            return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<String, String>(), null);
        }
    }

    private InputStream file(File dir, String p) throws IOException {
        if (dir != null) { File f = new File(dir, p); if (f.isFile()) return new FileInputStream(f); }
        return getAssets().open("www/" + p);
    }

    static boolean safe(String p) { return p.matches("[A-Za-z0-9_\\-]+(\\.[A-Za-z0-9_\\-]+)*(/[A-Za-z0-9_\\-]+(\\.[A-Za-z0-9_\\-]+)*)*"); }

    static String mime(String p) {
        if (p.endsWith(".html")) return "text/html";
        if (p.endsWith(".js")) return "text/javascript";
        if (p.endsWith(".jpg")) return "image/jpeg";
        if (p.endsWith(".png")) return "image/png";
        if (p.endsWith(".webp")) return "image/webp";
        if (p.endsWith(".json")) return "application/json";
        if (p.endsWith(".woff2")) return "font/woff2";
        return "application/octet-stream";
    }

    private void outside(Uri u) {
        if (!"https".equals(u.getScheme())) return;
        try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception e) { /* no browser */ }
    }

    private void say(final double p, final String err) {
        final String js = "window.__upd&&__upd(" + p + (err == null ? "" : "," + JSONObject.quote(err)) + ")";
        runOnUiThread(new Runnable() { public void run() { web.evaluateJavascript(js, null); } });
    }

    private void update() {
        File next = new File(getFilesDir(), "next");
        try {
            byte[] raw = get(BASE + "version.json?t=" + System.currentTimeMillis(), null, 0, 0);
            JSONObject j = new JSONObject(new String(raw, "UTF-8")), files = j.getJSONObject("files");
            long v = j.getLong("v");
            wipe(next);
            next.mkdirs();
            JSONObject packed = new JSONObject(new String(all(getAssets().open("www/version.json")), "UTF-8")).getJSONObject("files");
            File cur = live;
            JSONObject mine = cur == null ? packed : new JSONObject(new String(all(new FileInputStream(new File(cur, "version.json"))), "UTF-8")).getJSONObject("files");
            List<String> need = new ArrayList<>();
            double total = 1, done = 0;
            for (Iterator<String> it = files.keys(); it.hasNext();) {
                String p = it.next(), h = files.getJSONArray(p).getString(0);
                if (!safe(p)) throw new IOException("name");
                if (packed.has(p) && packed.getJSONArray(p).getString(0).equals(h)) continue;      // already in the app
                if (cur != null && mine.has(p) && mine.getJSONArray(p).getString(0).equals(h)) {   // already downloaded before
                    File f = make(next, p);
                    write(f, all(file(cur, p)));
                    continue;
                }
                need.add(p);
                total += files.getJSONArray(p).getLong(1);
            }
            for (String p : need) {
                JSONArray a = files.getJSONArray(p);
                byte[] d = get(BASE + p + "?v=" + v, this, done, total);
                StringBuilder x = new StringBuilder();
                for (byte c : MessageDigest.getInstance("SHA-256").digest(d)) x.append(String.format("%02x", c));
                if (!x.toString().equals(a.getString(0))) throw new IOException("hash " + p);
                write(make(next, p), d);
                done += a.getLong(1);
            }
            write(new File(next, "version.json"), raw);
            File dir = new File(getFilesDir(), "v" + v);
            wipe(dir);
            if (!next.renameTo(dir)) throw new IOException("rename");
            prefs.edit().putLong("v", v).commit();
            live = dir;
            say(100, null);
            runOnUiThread(new Runnable() { public void run() { web.clearCache(true); web.loadUrl(BASE); } });
        } catch (Exception e) {
            wipe(next);
            say(0, "ما قدرت أنزل التحديث، تأكد من النت");
        }
        busy = false;
    }

    private static File make(File dir, String p) { File f = new File(dir, p); f.getParentFile().mkdirs(); return f; }
    private static void write(File f, byte[] d) throws IOException { try (OutputStream o = new FileOutputStream(f)) { o.write(d); } }

    private static byte[] get(String url, Main m, double done, double total) throws IOException {
        HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
        c.setUseCaches(false);
        c.setConnectTimeout(15000);
        c.setReadTimeout(30000);
        try {
            if (c.getResponseCode() != 200) throw new IOException("http " + c.getResponseCode());
            ByteArrayOutputStream o = new ByteArrayOutputStream();
            byte[] b = new byte[65536];
            long t = 0;
            try (InputStream i = c.getInputStream()) {
                for (int n; (n = i.read(b)) > 0;) {
                    o.write(b, 0, n);
                    if (m != null && System.currentTimeMillis() - t > 120) { t = System.currentTimeMillis(); m.say(Math.min(99, (done + o.size()) / total * 100), null); }
                }
            }
            return o.toByteArray();
        } finally { c.disconnect(); }
    }

    private static byte[] all(InputStream in) throws IOException {
        try (InputStream i = in) {
            ByteArrayOutputStream o = new ByteArrayOutputStream();
            byte[] b = new byte[65536];
            for (int n; (n = i.read(b)) > 0;) o.write(b, 0, n);
            return o.toByteArray();
        }
    }

    private static void wipe(File f) {
        File[] l = f.listFiles();
        if (l != null) for (File x : l) wipe(x);
        f.delete();
    }

    /** What the game page may ask of the app. */
    class Bridge {
        @JavascriptInterface public int shell() { return SHELL; }
        @JavascriptInterface public void update() {
            if (busy) return;
            busy = true;
            new Thread(new Runnable() { public void run() { Main.this.update(); } }).start();
        }
        @JavascriptInterface public void openApk() {
            runOnUiThread(new Runnable() { public void run() { outside(Uri.parse(BASE + "app/train.apk")); } });
        }
    }

    private void full() {
        if (Build.VERSION.SDK_INT >= 30) {
            getWindow().setDecorFitsSystemWindows(false);
            WindowInsetsController c = getWindow().getInsetsController();
            if (c != null) {
                c.hide(WindowInsets.Type.systemBars());
                c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
            }
        } else getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
                | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override public void onWindowFocusChanged(boolean on) { super.onWindowFocusChanged(on); if (on) full(); }
    @Override protected void onPause() { super.onPause(); web.onPause(); web.pauseTimers(); }
    @Override protected void onResume() { super.onResume(); web.onResume(); web.resumeTimers(); full(); }
    @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }
    @Override public boolean onKeyDown(int k, KeyEvent e) {
        if (k != KeyEvent.KEYCODE_BACK) return super.onKeyDown(k, e);
        if (System.currentTimeMillis() - backAt < 2500) { finish(); return true; }
        backAt = System.currentTimeMillis();
        Toast.makeText(this, "اضغط رجوع مرة ثانية للخروج", Toast.LENGTH_SHORT).show();
        return true;
    }
}
