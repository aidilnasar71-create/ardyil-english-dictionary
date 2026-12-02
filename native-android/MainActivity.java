package com.ardyil.dictionary;

import android.Manifest;
import android.app.Activity;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.media.AudioAttributes;
import android.media.MediaRecorder;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.speech.tts.Voice;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.PermissionRequest;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.util.Base64;
import android.widget.FrameLayout;

import androidx.webkit.WebViewAssetLoader;
import androidx.webkit.WebViewClientCompat;

import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.Collections;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;
import java.util.Set;

import org.json.JSONObject;

/**
 * Native Android shell for ARDYIL. Audio recording and speech use Android APIs
 * so they do not depend on WebView getUserMedia or browser speech synthesis.
 */
public class MainActivity extends Activity {
    private static final int REQUEST_WEB_AUDIO = 7314;
    private static final int REQUEST_NATIVE_AUDIO = 7315;
    private static final int REQUEST_SAVE_FILE = 7316;
    private static final int MAX_EXPORT_BYTES = 8 * 1024 * 1024;
    private static final String APP_ASSET_HOST = "appassets.androidplatform.net";
    private static final String START_URL = "https://" + APP_ASSET_HOST + "/assets/index.html";
    private static final String RECORDING_URL =
            "https://" + APP_ASSET_HOST + "/recordings/latest.m4a";

    private WebView webView;
    private PermissionRequest pendingAudioRequest;
    private byte[] pendingExportBytes;
    private String pendingExportName = "ardyil-export.bin";
    private WebViewAssetLoader assetLoader;

    private MediaRecorder mediaRecorder;
    private File recordingFile;
    private boolean nativeRecording = false;
    private boolean pendingNativeStart = false;
    private boolean pendingNativeMicTest = false;

    private TextToSpeech textToSpeech;
    private boolean ttsInitializing = false;
    private boolean ttsReady = false;
    private String pendingSpeechText = "";
    private String pendingSpeechLocale = "en-US";
    private float pendingSpeechRate = 0.85f;
    private int pendingSpeechRepeats = 1;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        configureSystemBars();

        assetLoader = new WebViewAssetLoader.Builder()
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();

        webView = new WebView(this);
        webView.setBackgroundColor(Color.rgb(247, 246, 251));
        webView.setOverScrollMode(View.OVER_SCROLL_NEVER);
        webView.setVerticalScrollBarEnabled(false);
        webView.setHorizontalScrollBarEnabled(false);

        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setDatabaseEnabled(true);
        settings.setMediaPlaybackRequiresUserGesture(false);
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setAllowFileAccessFromFileURLs(false);
        settings.setAllowUniversalAccessFromFileURLs(false);
        settings.setSupportZoom(false);
        settings.setBuiltInZoomControls(false);
        settings.setDisplayZoomControls(false);
        settings.setJavaScriptCanOpenWindowsAutomatically(false);
        settings.setSupportMultipleWindows(false);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            settings.setSafeBrowsingEnabled(true);
        }

        webView.addJavascriptInterface(new ArdyilNativeBridge(), "ArdyilNative");

        webView.setWebViewClient(new WebViewClientCompat() {
            @Override
            public WebResourceResponse shouldInterceptRequest(
                    WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                if (uri == null || !"https".equalsIgnoreCase(uri.getScheme())
                        || !APP_ASSET_HOST.equalsIgnoreCase(uri.getHost())) {
                    return new WebResourceResponse("text/plain", "UTF-8", 403, "Blocked",
                            Collections.emptyMap(), new ByteArrayInputStream(new byte[0]));
                }
                if ("/recordings/latest.m4a".equals(uri.getPath())) {
                    return serveRecording(request);
                }
                return assetLoader.shouldInterceptRequest(uri);
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                return uri == null || !"https".equalsIgnoreCase(uri.getScheme())
                        || !APP_ASSET_HOST.equalsIgnoreCase(uri.getHost());
            }
        });

        webView.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onPermissionRequest(PermissionRequest request) {
                runOnUiThread(() -> handleWebPermissionRequest(request));
            }

            @Override
            public void onPermissionRequestCanceled(PermissionRequest request) {
                if (pendingAudioRequest == request) {
                    pendingAudioRequest = null;
                }
            }
        });

        FrameLayout root = new FrameLayout(this);
        root.addView(webView, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT,
                FrameLayout.LayoutParams.MATCH_PARENT));
        setContentView(root);

        if (savedInstanceState == null) {
            webView.loadUrl(START_URL);
        } else if (webView.restoreState(savedInstanceState) == null) {
            webView.loadUrl(START_URL);
        }
    }

    private void configureSystemBars() {
        Window window = getWindow();
        window.setStatusBarColor(Color.rgb(23, 21, 43));
        window.setNavigationBarColor(Color.rgb(23, 21, 43));
        window.setSoftInputMode(WindowManager.LayoutParams.SOFT_INPUT_ADJUST_RESIZE);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            window.setNavigationBarContrastEnforced(false);
            window.setStatusBarContrastEnforced(false);
        }
    }

    private void handleWebPermissionRequest(PermissionRequest request) {
        if (isFinishing() || isDestroyed()) {
            request.deny();
            return;
        }
        Uri origin = request.getOrigin();
        if (origin == null || !"https".equalsIgnoreCase(origin.getScheme())
                || !APP_ASSET_HOST.equalsIgnoreCase(origin.getHost())) {
            request.deny();
            return;
        }
        boolean audioRequested = false;
        for (String resource : request.getResources()) {
            if (PermissionRequest.RESOURCE_AUDIO_CAPTURE.equals(resource)) {
                audioRequested = true;
            } else {
                request.deny();
                return;
            }
        }
        if (!audioRequested) {
            request.deny();
            return;
        }
        if (checkSelfPermission(Manifest.permission.RECORD_AUDIO)
                == PackageManager.PERMISSION_GRANTED) {
            request.grant(new String[]{PermissionRequest.RESOURCE_AUDIO_CAPTURE});
            return;
        }
        if (pendingAudioRequest != null) pendingAudioRequest.deny();
        pendingAudioRequest = request;
        requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, REQUEST_WEB_AUDIO);
    }

    private void requestNativeMic(boolean shouldStart) {
        pendingNativeStart = shouldStart;
        pendingNativeMicTest = !shouldStart;
        if (checkSelfPermission(Manifest.permission.RECORD_AUDIO)
                == PackageManager.PERMISSION_GRANTED) {
            pendingNativeStart = false;
            pendingNativeMicTest = false;
            if (shouldStart) {
                startNativeRecording();
            } else {
                dispatchJs("ardyilNativeMicReady", "");
            }
            return;
        }
        requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, REQUEST_NATIVE_AUDIO);
    }

    private void startNativeRecording() {
        if (nativeRecording) {
            dispatchJs("ardyilNativeRecordError", "Perekaman sedang berjalan.");
            return;
        }
        try {
            File directory = new File(getFilesDir(), "recordings");
            if (!directory.exists() && !directory.mkdirs()) {
                throw new IllegalStateException("Folder penyimpanan rekaman tidak dapat dibuat.");
            }
            recordingFile = new File(directory, "latest.m4a");
            if (recordingFile.exists() && !recordingFile.delete()) {
                throw new IllegalStateException("Rekaman lama tidak dapat diganti.");
            }

            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
                mediaRecorder = new MediaRecorder(this);
            } else {
                mediaRecorder = new MediaRecorder();
            }
            mediaRecorder.setAudioSource(MediaRecorder.AudioSource.MIC);
            mediaRecorder.setOutputFormat(MediaRecorder.OutputFormat.MPEG_4);
            mediaRecorder.setAudioEncoder(MediaRecorder.AudioEncoder.AAC);
            mediaRecorder.setAudioSamplingRate(44100);
            mediaRecorder.setAudioEncodingBitRate(128000);
            mediaRecorder.setOutputFile(recordingFile.getAbsolutePath());
            mediaRecorder.prepare();
            mediaRecorder.start();
            nativeRecording = true;
            dispatchJs("ardyilNativeRecordStarted", "");
        } catch (Exception e) {
            releaseRecorder();
            dispatchJs("ardyilNativeRecordError",
                    "Gagal memulai rekaman: " + safeMessage(e));
        }
    }

    private void stopNativeRecording() {
        if (mediaRecorder == null || !nativeRecording) {
            dispatchJs("ardyilNativeRecordError", "Belum ada rekaman yang sedang berjalan.");
            return;
        }
        try {
            mediaRecorder.stop();
            nativeRecording = false;
            releaseRecorder();
            if (recordingFile == null || !recordingFile.exists() || recordingFile.length() < 700) {
                throw new IllegalStateException("File rekaman kosong. Coba bicara lebih lama.");
            }
            dispatchJs("ardyilNativeRecordComplete", RECORDING_URL);
        } catch (RuntimeException e) {
            nativeRecording = false;
            releaseRecorder();
            if (recordingFile != null) recordingFile.delete();
            dispatchJs("ardyilNativeRecordError",
                    "Rekaman terlalu singkat atau gagal disimpan. Coba rekam beberapa detik lagi.");
        }
    }

    private void releaseRecorder() {
        if (mediaRecorder != null) {
            try { mediaRecorder.reset(); } catch (Exception ignored) {}
            try { mediaRecorder.release(); } catch (Exception ignored) {}
            mediaRecorder = null;
        }
        nativeRecording = false;
    }

    private WebResourceResponse serveRecording(WebResourceRequest request) {
        if (recordingFile == null || !recordingFile.exists()) {
            return new WebResourceResponse("text/plain", "UTF-8", 404, "Not Found",
                    Collections.emptyMap(),
                    new ByteArrayInputStream("Recording not found".getBytes()));
        }
        try {
            long total = recordingFile.length();
            long start = 0;
            long end = total - 1;
            boolean partial = false;
            String range = null;
            if (request.getRequestHeaders() != null) {
                for (Map.Entry<String, String> header : request.getRequestHeaders().entrySet()) {
                    if ("Range".equalsIgnoreCase(header.getKey())) {
                        range = header.getValue();
                        break;
                    }
                }
            }
            if (range != null && range.startsWith("bytes=")) {
                String[] parts = range.substring(6).split("-", 2);
                start = Long.parseLong(parts[0]);
                if (parts.length > 1 && !parts[1].isEmpty()) {
                    end = Math.min(end, Long.parseLong(parts[1]));
                }
                if (start < 0 || start > end || start >= total) {
                    return new WebResourceResponse("audio/mp4", "UTF-8", 416,
                            "Range Not Satisfiable", Collections.emptyMap(),
                            new ByteArrayInputStream(new byte[0]));
                }
                partial = true;
            }
            FileInputStream input = new FileInputStream(recordingFile);
            long skipped = 0;
            while (skipped < start) {
                long amount = input.skip(start - skipped);
                if (amount <= 0) break;
                skipped += amount;
            }
            long length = end - start + 1;
            Map<String, String> headers = new HashMap<>();
            headers.put("Accept-Ranges", "bytes");
            headers.put("Content-Length", String.valueOf(length));
            headers.put("Cache-Control", "no-store");
            if (partial) headers.put("Content-Range",
                    "bytes " + start + "-" + end + "/" + total);
            return new WebResourceResponse("audio/mp4", "UTF-8",
                    partial ? 206 : 200, partial ? "Partial Content" : "OK",
                    headers, new LimitedInputStream(input, length));
        } catch (Exception e) {
            return new WebResourceResponse("text/plain", "UTF-8", 500, "Read Error",
                    Collections.emptyMap(),
                    new ByteArrayInputStream(safeMessage(e).getBytes()));
        }
    }

    private static final class LimitedInputStream extends java.io.FilterInputStream {
        private long remaining;
        LimitedInputStream(InputStream input, long length) {
            super(input);
            remaining = length;
        }
        @Override public int read() throws java.io.IOException {
            if (remaining <= 0) return -1;
            int value = super.read();
            if (value >= 0) remaining--;
            return value;
        }
        @Override public int read(byte[] buffer, int offset, int length)
                throws java.io.IOException {
            if (remaining <= 0) return -1;
            int count = super.read(buffer, offset, (int) Math.min(length, remaining));
            if (count > 0) remaining -= count;
            return count;
        }
    }

    private void speakNative(String text, String language, float rate, int repeats) {
        pendingSpeechText = text == null ? "" : text.trim();
        pendingSpeechLocale = (language == null || language.trim().isEmpty()) ? "en-US" : language;
        pendingSpeechRate = Math.max(0.5f, Math.min(1.5f, rate));
        pendingSpeechRepeats = Math.max(1, Math.min(3, repeats));
        if (pendingSpeechText.isEmpty()) return;

        if (ttsReady && textToSpeech != null) {
            speakPendingText();
            return;
        }
        if (ttsInitializing) return;

        ttsInitializing = true;
        textToSpeech = new TextToSpeech(this, status -> {
            ttsInitializing = false;
            if (status == TextToSpeech.SUCCESS && textToSpeech != null) {
                ttsReady = true;
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.LOLLIPOP) {
                    AudioAttributes attributes = new AudioAttributes.Builder()
                            .setUsage(AudioAttributes.USAGE_MEDIA)
                            .setContentType(AudioAttributes.CONTENT_TYPE_SPEECH)
                            .build();
                    textToSpeech.setAudioAttributes(attributes);
                }
                speakPendingText();
            } else {
                dispatchJs("ardyilNativeSpeechError",
                        "Mesin Text-to-Speech Android tidak tersedia. Pasang atau aktifkan layanan Text-to-Speech di Setelan HP.");
            }
        });
    }

    /**
     * Pick the best installed voice for this language. Keep synthesis local so
     * the offline academy never silently depends on a network-only voice.
     * Female metadata is preferred when the engine exposes it, but is not
     * required because Android voice-gender metadata is not standardized.
     */
    private Voice findPreferredLocalVoice(Locale targetLocale) {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.LOLLIPOP
                || textToSpeech == null) return null;
        try {
            Set<Voice> voices = textToSpeech.getVoices();
            if (voices == null) return null;

            Voice bestFemaleLocal = null;
            Voice bestLocal = null;
            int bestFemaleScore = Integer.MIN_VALUE;
            int bestLocalScore = Integer.MIN_VALUE;

            for (Voice voice : voices) {
                if (voice == null || voice.getLocale() == null
                        || !targetLocale.getLanguage().equals(voice.getLocale().getLanguage())
                        || voice.isNetworkConnectionRequired()) {
                    continue;
                }

                Set<String> features = voice.getFeatures();
                if (features != null
                        && features.contains(TextToSpeech.Engine.KEY_FEATURE_NOT_INSTALLED)) {
                    continue;
                }

                String identity = String.valueOf(voice.getName()).toLowerCase(Locale.ROOT);
                if (features != null) {
                    for (String feature : features) {
                        identity += " " + String.valueOf(feature).toLowerCase(Locale.ROOT);
                    }
                }

                boolean female = identity.contains("female")
                        || identity.contains("woman")
                        || identity.contains("feminine");

                // Android documents higher quality values as better and lower
                // latency values as faster. Prefer the requested regional locale.
                int score = voice.getQuality() * 1000
                        + (targetLocale.equals(voice.getLocale()) ? 250 : 0)
                        - Math.min(voice.getLatency(), 500);
                if (score > bestLocalScore) {
                    bestLocalScore = score;
                    bestLocal = voice;
                }
                if (female && score > bestFemaleScore) {
                    bestFemaleScore = score;
                    bestFemaleLocal = voice;
                }
            }
            return bestFemaleLocal != null ? bestFemaleLocal : bestLocal;
        } catch (Exception ignored) {
            return null;
        }
    }

    private void speakPendingText() {
        if (!ttsReady || textToSpeech == null) return;
        Locale locale = Locale.forLanguageTag(pendingSpeechLocale);
        if (textToSpeech.isLanguageAvailable(locale) < TextToSpeech.LANG_AVAILABLE) {
            locale = Locale.US;
        }
        int languageResult = textToSpeech.setLanguage(locale);
        if (languageResult == TextToSpeech.LANG_MISSING_DATA
                || languageResult == TextToSpeech.LANG_NOT_SUPPORTED) {
            dispatchJs("ardyilNativeSpeechError",
                    "Paket suara bahasa ini belum tersedia. Pasang suara bahasa yang sesuai di pengaturan Text-to-Speech Android.");
            return;
        }

        Voice preferredLocal = findPreferredLocalVoice(locale);
        if (preferredLocal != null) {
            textToSpeech.setVoice(preferredLocal);
        }

        // Keep pitch close to the engine's natural register. Naturalness comes
        // primarily from the installed voice model, not from artificially
        // raising pitch.
        textToSpeech.setPitch(1.0f);

        String normalized = pendingSpeechText.replaceAll("\\s+", " ").trim();
        String[] sentences = normalized.split("(?<=[.!?])\\s+");
        if (sentences.length == 0) sentences = new String[]{normalized};

        for (int repeat = 0; repeat < pendingSpeechRepeats; repeat++) {
            for (int index = 0; index < sentences.length; index++) {
                String sentence = sentences[index].trim();
                if (sentence.isEmpty()) continue;

                textToSpeech.setSpeechRate(pendingSpeechRate);
                String utteranceId = "ARDYIL_SPEECH_" + System.currentTimeMillis()
                        + "_" + repeat + "_" + index;
                textToSpeech.speak(sentence,
                        repeat == 0 && index == 0
                                ? TextToSpeech.QUEUE_FLUSH : TextToSpeech.QUEUE_ADD,
                        null, utteranceId);

                // A short local silence between sentences gives the listener
                // time to process each thought and makes long explanations less rushed.
                if (index < sentences.length - 1
                        && Build.VERSION.SDK_INT >= Build.VERSION_CODES.LOLLIPOP) {
                    textToSpeech.playSilentUtterance(
                            150L, TextToSpeech.QUEUE_ADD, utteranceId + "_pause");
                }
            }
        }
    }

    private void dispatchJs(String callback, String message) {
        if (webView == null) return;
        String quoted = JSONObject.quote(message == null ? "" : message);
        webView.post(() -> {
            if (webView != null) {
                webView.evaluateJavascript(
                        "if(window." + callback + ")window." + callback + "(" + quoted + ");",
                        null);
            }
        });
    }

    private void requestSaveExport(String fileName, String mimeType, String base64Data) {
        try {
            if (base64Data == null || base64Data.length() > 12 * 1024 * 1024) {
                throw new IllegalArgumentException("Ukuran file terlalu besar untuk disimpan.");
            }
            byte[] bytes = Base64.decode(base64Data, Base64.DEFAULT);
            if (bytes.length == 0 || bytes.length > MAX_EXPORT_BYTES) {
                throw new IllegalArgumentException("File kosong atau melebihi batas 8 MB.");
            }
            String safeName = fileName == null ? "ardyil-export.bin" : fileName.replaceAll("[^A-Za-z0-9._-]", "_");
            if (safeName.trim().isEmpty()) safeName = "ardyil-export.bin";
            String safeMime = mimeType == null || mimeType.trim().isEmpty()
                    ? "application/octet-stream" : mimeType.trim();
            pendingExportBytes = bytes;
            pendingExportName = safeName;
            Intent create = new Intent(Intent.ACTION_CREATE_DOCUMENT);
            create.addCategory(Intent.CATEGORY_OPENABLE);
            create.setType(safeMime);
            create.putExtra(Intent.EXTRA_TITLE, safeName);
            startActivityForResult(create, REQUEST_SAVE_FILE);
        } catch (Exception e) {
            pendingExportBytes = null;
            dispatchJs("ardyilNativeFileError", safeMessage(e));
        }
    }

    private static String safeMessage(Exception e) {
        String message = e.getMessage();
        return message == null || message.trim().isEmpty()
                ? e.getClass().getSimpleName() : message;
    }

    public final class ArdyilNativeBridge {
        @JavascriptInterface
        public void testMic() {
            runOnUiThread(() -> requestNativeMic(false));
        }

        @JavascriptInterface
        public void startRecording() {
            runOnUiThread(() -> requestNativeMic(true));
        }

        @JavascriptInterface
        public void stopRecording() {
            runOnUiThread(MainActivity.this::stopNativeRecording);
        }

        @JavascriptInterface
        public void speak(String text, String language, float rate, int repeats) {
            runOnUiThread(() -> speakNative(text, language, rate, repeats));
        }

        @JavascriptInterface
        public void stopSpeech() {
            runOnUiThread(() -> {
                if (textToSpeech != null) textToSpeech.stop();
            });
        }

        @JavascriptInterface
        public void saveFile(String fileName, String mimeType, String base64Data) {
            runOnUiThread(() -> requestSaveExport(fileName, mimeType, base64Data));
        }

        @JavascriptInterface
        public void closeApp() {
            runOnUiThread(() -> {
                if (!isFinishing()) finish();
            });
        }

        @JavascriptInterface
        public void shareText(String title, String text) {
            runOnUiThread(() -> {
                try {
                    Intent send = new Intent(Intent.ACTION_SEND);
                    send.setType("text/plain");
                    send.putExtra(Intent.EXTRA_SUBJECT,
                            title == null || title.trim().isEmpty() ? "ARDYIL" : title.trim());
                    send.putExtra(Intent.EXTRA_TEXT, text == null ? "" : text);
                    startActivity(Intent.createChooser(send, "Bagikan ARDYIL"));
                } catch (Exception e) {
                    dispatchJs("ardyilNativeShareError",
                            "Menu berbagi tidak tersedia pada perangkat ini. " + safeMessage(e));
                }
            });
        }
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, String[] permissions,
                                           int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == REQUEST_NATIVE_AUDIO) {
            boolean granted = grantResults.length > 0
                    && grantResults[0] == PackageManager.PERMISSION_GRANTED;
            boolean start = pendingNativeStart;
            boolean test = pendingNativeMicTest;
            pendingNativeStart = false;
            pendingNativeMicTest = false;
            if (granted) {
                if (start) startNativeRecording();
                else if (test) dispatchJs("ardyilNativeMicReady", "");
            } else {
                dispatchJs("ardyilNativeRecordError",
                        "Izin mikrofon belum diberikan. Buka Setelan Android → Aplikasi → ARDYIL → Izin → Mikrofon, lalu pilih Izinkan.");
            }
            return;
        }

        if (requestCode != REQUEST_WEB_AUDIO) return;
        PermissionRequest request = pendingAudioRequest;
        pendingAudioRequest = null;
        if (request == null) return;
        boolean granted = grantResults.length > 0
                && grantResults[0] == PackageManager.PERMISSION_GRANTED;
        if (granted && !isFinishing() && !isDestroyed()) {
            request.grant(new String[]{PermissionRequest.RESOURCE_AUDIO_CAPTURE});
        } else {
            request.deny();
        }
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode != REQUEST_SAVE_FILE) return;
        byte[] bytes = pendingExportBytes;
        String name = pendingExportName;
        pendingExportBytes = null;
        pendingExportName = "ardyil-export.bin";
        if (resultCode != RESULT_OK || data == null || data.getData() == null) {
            dispatchJs("ardyilNativeFileError", "Penyimpanan file dibatalkan.");
            return;
        }
        if (bytes == null || bytes.length == 0) {
            dispatchJs("ardyilNativeFileError", "Data file tidak tersedia. Coba ekspor kembali.");
            return;
        }
        try (OutputStream output = getContentResolver().openOutputStream(data.getData())) {
            if (output == null) throw new IllegalStateException("Lokasi penyimpanan tidak dapat dibuka.");
            output.write(bytes);
            output.flush();
            dispatchJs("ardyilNativeFileSaved", name);
        } catch (Exception e) {
            dispatchJs("ardyilNativeFileError", "Gagal menyimpan file: " + safeMessage(e));
        }
    }

    @Override
    protected void onPause() {
        // Do not leave the microphone or speech engine active after ARDYIL goes to background.
        if (nativeRecording) stopNativeRecording();
        if (textToSpeech != null) textToSpeech.stop();
        if (webView != null) webView.onPause();
        super.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (webView != null) webView.onResume();
    }

    @Override
    protected void onSaveInstanceState(Bundle outState) {
        if (webView != null) webView.saveState(outState);
        super.onSaveInstanceState(outState);
    }

    @Override
    public void onBackPressed() {
        if (webView == null || isFinishing()) {
            super.onBackPressed();
            return;
        }
        // Let ARDYIL close the current overlay or return through its page stack
        // before the native Activity is allowed to finish.
        webView.evaluateJavascript(
                "(function(){if(typeof window.ardyilHandleSystemBack==='function'){"
                        + "window.ardyilHandleSystemBack();return 'handled';}"
                        + "return 'unhandled';})()",
                value -> {
                    if ("\"unhandled\"".equals(value) && !isFinishing()) {
                        MainActivity.super.onBackPressed();
                    }
                });
    }

    @Override
    protected void onDestroy() {
        if (pendingAudioRequest != null) {
            pendingAudioRequest.deny();
            pendingAudioRequest = null;
        }
        if (nativeRecording) {
            try { mediaRecorder.stop(); } catch (Exception ignored) {}
        }
        releaseRecorder();
        if (textToSpeech != null) {
            textToSpeech.stop();
            textToSpeech.shutdown();
            textToSpeech = null;
        }
        if (webView != null) {
            webView.stopLoading();
            webView.removeJavascriptInterface("ArdyilNative");
            webView.setWebChromeClient(null);
            webView.setWebViewClient(null);
            webView.destroy();
            webView = null;
        }
        super.onDestroy();
    }
}