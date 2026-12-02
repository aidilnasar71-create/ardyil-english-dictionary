package com.ardyil.dictionary;

import android.Manifest;
import android.app.Activity;
import android.app.AlarmManager;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.location.Address;
import android.location.Geocoder;
import android.location.Location;
import android.location.LocationManager;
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
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.Calendar;
import java.util.Collections;
import java.util.HashMap;
import java.util.Locale;
import java.util.List;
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
    private static final int REQUEST_NOTIFICATIONS = 7317;
    private static final int REQUEST_WEB_CAMERA = 7318;
    private static final int REQUEST_PROFILE_PHOTO = 7319;
    private static final int REQUEST_APPROXIMATE_LOCATION = 7320;
    private static final int DAILY_NOTIFICATION_REQUEST = 56320;
    private static final int DAILY_NOTIFICATION_ID = 56321;
    private static final String NOTIFICATION_CHANNEL_ID = "ardyil_daily_learning";
    private static final String NOTIFICATION_PREFS = "ardyil_local_notification_prefs";
    private static final int MAX_EXPORT_BYTES = 8 * 1024 * 1024;
    private static final String APP_ASSET_HOST = "appassets.androidplatform.net";
    private static final String START_URL = "https://" + APP_ASSET_HOST + "/assets/index.html";
    private static final String RECORDING_URL =
            "https://" + APP_ASSET_HOST + "/recordings/latest.m4a";

    private WebView webView;
    private PermissionRequest pendingAudioRequest;
    private PermissionRequest pendingCameraRequest;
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
        createNotificationChannel(this);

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
                if (pendingAudioRequest == request) pendingAudioRequest = null;
                if (pendingCameraRequest == request) pendingCameraRequest = null;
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
        boolean cameraRequested = false;
        for (String resource : request.getResources()) {
            if (PermissionRequest.RESOURCE_AUDIO_CAPTURE.equals(resource)) {
                audioRequested = true;
            } else if (PermissionRequest.RESOURCE_VIDEO_CAPTURE.equals(resource)) {
                cameraRequested = true;
            } else {
                request.deny();
                return;
            }
        }
        // ARDYIL asks for microphone and camera in separate, user-triggered actions.
        if (audioRequested == cameraRequested) {
            request.deny();
            return;
        }
        if (cameraRequested) {
            if (Build.VERSION.SDK_INT < Build.VERSION_CODES.M
                    || checkSelfPermission(Manifest.permission.CAMERA)
                    == PackageManager.PERMISSION_GRANTED) {
                request.grant(new String[]{PermissionRequest.RESOURCE_VIDEO_CAPTURE});
                return;
            }
            if (pendingCameraRequest != null) pendingCameraRequest.deny();
            pendingCameraRequest = request;
            requestPermissions(new String[]{Manifest.permission.CAMERA}, REQUEST_WEB_CAMERA);
            return;
        }
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.M
                || checkSelfPermission(Manifest.permission.RECORD_AUDIO)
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


    private void openProfilePhotoPicker() {
        try {
            Intent picker = new Intent(Intent.ACTION_OPEN_DOCUMENT);
            picker.addCategory(Intent.CATEGORY_OPENABLE);
            picker.setType("image/*");
            picker.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
            startActivityForResult(picker, REQUEST_PROFILE_PHOTO);
        } catch (Exception e) {
            dispatchJs("ardyilNativeProfilePhotoError",
                    "Pemilih foto tidak tersedia. " + safeMessage(e));
        }
    }

    private void processProfilePhoto(Uri uri) {
        if (uri == null) {
            dispatchJs("ardyilNativeProfilePhotoError", "Foto tidak dipilih.");
            return;
        }
        try {
            try (android.content.res.AssetFileDescriptor descriptor =
                         getContentResolver().openAssetFileDescriptor(uri, "r")) {
                if (descriptor != null && descriptor.getLength() > 20L * 1024L * 1024L) {
                    throw new IllegalArgumentException("Ukuran foto sumber melebihi 20 MB.");
                }
            }

            BitmapFactory.Options bounds = new BitmapFactory.Options();
            bounds.inJustDecodeBounds = true;
            try (InputStream input = getContentResolver().openInputStream(uri)) {
                if (input == null) throw new IllegalStateException("File foto tidak dapat dibuka.");
                BitmapFactory.decodeStream(input, null, bounds);
            }
            if (bounds.outWidth <= 0 || bounds.outHeight <= 0) {
                throw new IllegalArgumentException("File yang dipilih bukan foto yang dapat dibaca.");
            }
            int sample = 1;
            int longest = Math.max(bounds.outWidth, bounds.outHeight);
            while (longest / sample > 1200) sample *= 2;

            BitmapFactory.Options decode = new BitmapFactory.Options();
            decode.inSampleSize = sample;
            decode.inPreferredConfig = Bitmap.Config.ARGB_8888;
            Bitmap source;
            try (InputStream input = getContentResolver().openInputStream(uri)) {
                if (input == null) throw new IllegalStateException("File foto tidak dapat dibuka.");
                source = BitmapFactory.decodeStream(input, null, decode);
            }
            if (source == null) throw new IllegalArgumentException("Foto tidak dapat diproses.");

            int side = Math.min(source.getWidth(), source.getHeight());
            int left = (source.getWidth() - side) / 2;
            int top = (source.getHeight() - side) / 2;
            Bitmap cropped = Bitmap.createBitmap(source, left, top, side, side);
            Bitmap scaled = Bitmap.createScaledBitmap(cropped, 512, 512, true);
            Bitmap jpeg = Bitmap.createBitmap(512, 512, Bitmap.Config.RGB_565);
            Canvas canvas = new Canvas(jpeg);
            canvas.drawColor(Color.WHITE);
            Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
            canvas.drawBitmap(scaled, 0, 0, paint);

            ByteArrayOutputStream output = new ByteArrayOutputStream();
            jpeg.compress(Bitmap.CompressFormat.JPEG, 84, output);
            if (output.size() > 360 * 1024) {
                output.reset();
                jpeg.compress(Bitmap.CompressFormat.JPEG, 74, output);
            }
            if (output.size() > 360 * 1024) {
                throw new IllegalArgumentException("Foto masih terlalu besar setelah diperkecil. Pilih foto lain.");
            }
            String dataUrl = "data:image/jpeg;base64,"
                    + Base64.encodeToString(output.toByteArray(), Base64.NO_WRAP);
            dispatchJs("ardyilNativeProfilePhotoResult", dataUrl);

            if (jpeg != scaled && !jpeg.isRecycled()) jpeg.recycle();
            if (scaled != cropped && !scaled.isRecycled()) scaled.recycle();
            if (cropped != source && !cropped.isRecycled()) cropped.recycle();
            if (!source.isRecycled()) source.recycle();
        } catch (Exception e) {
            dispatchJs("ardyilNativeProfilePhotoError",
                    "Foto belum dapat digunakan. Coba pilih JPG atau PNG lain. " + safeMessage(e));
        }
    }

    private void requestApproximateLocation() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M
                && checkSelfPermission(Manifest.permission.ACCESS_COARSE_LOCATION)
                != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(
                    new String[]{Manifest.permission.ACCESS_COARSE_LOCATION},
                    REQUEST_APPROXIMATE_LOCATION);
            return;
        }
        findApproximateProfileArea();
    }

    private void findApproximateProfileArea() {
        try {
            LocationManager manager =
                    (LocationManager) getSystemService(Context.LOCATION_SERVICE);
            if (manager == null) {
                dispatchJs("ardyilNativeApproximateLocationError",
                        "Layanan lokasi Android tidak tersedia.");
                return;
            }
            String provider = null;
            if (manager.isProviderEnabled(LocationManager.NETWORK_PROVIDER)) {
                provider = LocationManager.NETWORK_PROVIDER;
            } else if (manager.isProviderEnabled(LocationManager.GPS_PROVIDER)) {
                provider = LocationManager.GPS_PROVIDER;
            }
            if (provider == null) {
                dispatchJs("ardyilNativeApproximateLocationError",
                        "Aktifkan layanan Lokasi Android, lalu coba lagi. Kamu tetap bisa mengisi daerah secara manual.");
                return;
            }
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                manager.getCurrentLocation(provider, null, getMainExecutor(),
                        this::resolveApproximateLocation);
            } else {
                Location location = manager.getLastKnownLocation(provider);
                resolveApproximateLocation(location);
            }
        } catch (SecurityException e) {
            dispatchJs("ardyilNativeApproximateLocationError",
                    "Izin lokasi perkiraan belum diberikan. Kamu bisa mengisi daerah secara manual.");
        } catch (Exception e) {
            dispatchJs("ardyilNativeApproximateLocationError",
                    "Lokasi perkiraan tidak tersedia. " + safeMessage(e));
        }
    }

    private void resolveApproximateLocation(Location location) {
        if (location == null) {
            dispatchJs("ardyilNativeApproximateLocationError",
                    "Android belum mendapatkan lokasi perkiraan. Coba lagi atau isi daerah secara manual.");
            return;
        }
        // Only reverse-geocode a one-time approximate fix. Coordinates are never sent to the WebView or saved.
        new Thread(() -> {
            try {
                if (!Geocoder.isPresent()) {
                    throw new IllegalStateException("Layanan nama kota tidak tersedia pada perangkat.");
                }
                Geocoder geocoder = new Geocoder(this, new Locale("id", "ID"));
                List<Address> addresses = geocoder.getFromLocation(
                        location.getLatitude(), location.getLongitude(), 1);
                if (addresses == null || addresses.isEmpty()) {
                    throw new IllegalStateException("Nama kota/daerah belum dapat ditemukan.");
                }
                Address address = addresses.get(0);
                String region = firstNonBlank(
                        address.getLocality(),
                        address.getSubAdminArea(),
                        address.getSubLocality(),
                        address.getAdminArea());
                String country = firstNonBlank(address.getCountryName(), "");
                if (region.isEmpty()) {
                    throw new IllegalStateException("Nama daerah belum tersedia dari layanan lokasi.");
                }
                JSONObject result = new JSONObject();
                result.put("region", region);
                result.put("country", country);
                dispatchJs("ardyilNativeApproximateLocationResult", result.toString());
            } catch (Exception e) {
                dispatchJs("ardyilNativeApproximateLocationError",
                        "Nama kota/daerah tidak ditemukan. Isi daerah secara manual.");
            }
        }, "ardyil-approximate-geocoder").start();
    }

    private static String firstNonBlank(String first, String second,
                                        String third, String fourth) {
        for (String value : new String[]{first, second, third, fourth}) {
            if (value != null && !value.trim().isEmpty()) return value.trim();
        }
        return "";
    }

    private static String firstNonBlank(String first, String second) {
        if (first != null && !first.trim().isEmpty()) return first.trim();
        return second == null ? "" : second.trim();
    }

    private static boolean notificationsAllowed(Context context) {
        if (Build.VERSION.SDK_INT >= 33
                && context.checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS)
                != PackageManager.PERMISSION_GRANTED) {
            return false;
        }
        NotificationManager manager =
                (NotificationManager) context.getSystemService(Context.NOTIFICATION_SERVICE);
        return manager != null && (Build.VERSION.SDK_INT < 24 || manager.areNotificationsEnabled());
    }

    private static void createNotificationChannel(Context context) {
        if (Build.VERSION.SDK_INT < 26) return;
        NotificationManager manager =
                (NotificationManager) context.getSystemService(Context.NOTIFICATION_SERVICE);
        if (manager == null) return;
        NotificationChannel channel = new NotificationChannel(
                NOTIFICATION_CHANNEL_ID,
                "Pengingat belajar ARDYIL",
                NotificationManager.IMPORTANCE_DEFAULT);
        channel.setDescription("Pengingat harian untuk melanjutkan belajar bahasa Inggris.");
        manager.createNotificationChannel(channel);
    }

    private static PendingIntent dailyReminderPendingIntent(Context context,
                                                             String title,
                                                             String body) {
        Intent intent = new Intent(context, MainActivity.ArdyilNotificationReceiver.class);
        intent.putExtra("title", title);
        intent.putExtra("body", body);
        int flags = PendingIntent.FLAG_UPDATE_CURRENT;
        if (Build.VERSION.SDK_INT >= 23) flags |= PendingIntent.FLAG_IMMUTABLE;
        return PendingIntent.getBroadcast(context, DAILY_NOTIFICATION_REQUEST, intent, flags);
    }

    private static void scheduleDailyReminder(Context context, int hour, int minute,
                                               String title, String body) {
        AlarmManager alarm = (AlarmManager) context.getSystemService(Context.ALARM_SERVICE);
        if (alarm == null) throw new IllegalStateException("Layanan pengingat Android tidak tersedia.");
        Calendar next = Calendar.getInstance();
        next.set(Calendar.HOUR_OF_DAY, Math.max(0, Math.min(23, hour)));
        next.set(Calendar.MINUTE, Math.max(0, Math.min(59, minute)));
        next.set(Calendar.SECOND, 0);
        next.set(Calendar.MILLISECOND, 0);
        if (next.getTimeInMillis() <= System.currentTimeMillis()) {
            next.add(Calendar.DAY_OF_YEAR, 1);
        }
        PendingIntent pending = dailyReminderPendingIntent(context, title, body);
        alarm.setInexactRepeating(
                AlarmManager.RTC_WAKEUP,
                next.getTimeInMillis(),
                AlarmManager.INTERVAL_DAY,
                pending);
    }

    private void requestNotificationPermission() {
        createNotificationChannel(this);
        if (Build.VERSION.SDK_INT >= 33
                && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS)
                != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(
                    new String[]{Manifest.permission.POST_NOTIFICATIONS},
                    REQUEST_NOTIFICATIONS);
        } else {
            dispatchJs("ardyilNotificationPermissionResult",
                    notificationsAllowed(this) ? "granted" : "denied");
        }
    }

    private void scheduleDailyNotification(int hour, int minute, String title, String body) {
        if (!notificationsAllowed(this)) {
            dispatchJs("ardyilNotificationScheduleResult", "denied");
            return;
        }
        String safeTitle = title == null || title.trim().isEmpty()
                ? "Waktunya belajar bahasa Inggris" : title.trim();
        String safeBody = body == null || body.trim().isEmpty()
                ? "Lanjutkan perjalanan belajarmu di ARDYIL." : body.trim();
        try {
            scheduleDailyReminder(this, hour, minute, safeTitle, safeBody);
            getSharedPreferences(NOTIFICATION_PREFS, MODE_PRIVATE).edit()
                    .putBoolean("enabled", true)
                    .putInt("hour", Math.max(0, Math.min(23, hour)))
                    .putInt("minute", Math.max(0, Math.min(59, minute)))
                    .putString("title", safeTitle)
                    .putString("body", safeBody)
                    .apply();
            dispatchJs("ardyilNotificationScheduleResult", "scheduled");
        } catch (Exception e) {
            dispatchJs("ardyilNotificationScheduleResult", "failed");
        }
    }

    private void cancelDailyNotification() {
        AlarmManager alarm = (AlarmManager) getSystemService(Context.ALARM_SERVICE);
        PendingIntent pending = dailyReminderPendingIntent(
                this, "Waktunya belajar bahasa Inggris",
                "Lanjutkan perjalanan belajarmu di ARDYIL.");
        if (alarm != null) alarm.cancel(pending);
        pending.cancel();
        getSharedPreferences(NOTIFICATION_PREFS, MODE_PRIVATE).edit()
                .putBoolean("enabled", false)
                .apply();
        NotificationManager manager =
                (NotificationManager) getSystemService(Context.NOTIFICATION_SERVICE);
        if (manager != null) manager.cancel(DAILY_NOTIFICATION_ID);
    }

    private static void postReminderNotification(Context context, String title, String body) {
        if (!notificationsAllowed(context)) return;
        createNotificationChannel(context);
        Intent launch = new Intent(context, MainActivity.class);
        launch.setFlags(Intent.FLAG_ACTIVITY_CLEAR_TOP | Intent.FLAG_ACTIVITY_SINGLE_TOP);
        int flags = PendingIntent.FLAG_UPDATE_CURRENT;
        if (Build.VERSION.SDK_INT >= 23) flags |= PendingIntent.FLAG_IMMUTABLE;
        PendingIntent contentIntent = PendingIntent.getActivity(
                context, DAILY_NOTIFICATION_ID, launch, flags);
        Notification.Builder builder = Build.VERSION.SDK_INT >= 26
                ? new Notification.Builder(context, NOTIFICATION_CHANNEL_ID)
                : new Notification.Builder(context);
        String safeTitle = title == null ? "ARDYIL" : title;
        String safeBody = body == null ? "Waktunya melanjutkan belajar." : body;
        Notification notification = builder
                .setSmallIcon(android.R.drawable.ic_dialog_info)
                .setContentTitle(safeTitle)
                .setContentText(safeBody)
                .setStyle(new Notification.BigTextStyle().bigText(safeBody))
                .setCategory(Notification.CATEGORY_REMINDER)
                .setAutoCancel(true)
                .setContentIntent(contentIntent)
                .setPriority(Notification.PRIORITY_DEFAULT)
                .build();
        NotificationManager manager =
                (NotificationManager) context.getSystemService(Context.NOTIFICATION_SERVICE);
        if (manager != null) manager.notify(DAILY_NOTIFICATION_ID, notification);
    }

    public static class ArdyilNotificationReceiver extends BroadcastReceiver {
        @Override
        public void onReceive(Context context, Intent intent) {
            String title = intent == null ? null : intent.getStringExtra("title");
            String body = intent == null ? null : intent.getStringExtra("body");
            postReminderNotification(context, title, body);
        }
    }

    public static class ArdyilBootReceiver extends BroadcastReceiver {
        @Override
        public void onReceive(Context context, Intent intent) {
            if (intent == null || !Intent.ACTION_BOOT_COMPLETED.equals(intent.getAction())) return;
            SharedPreferences prefs =
                    context.getSharedPreferences(NOTIFICATION_PREFS, Context.MODE_PRIVATE);
            if (!prefs.getBoolean("enabled", false) || !notificationsAllowed(context)) return;
            scheduleDailyReminder(
                    context,
                    prefs.getInt("hour", 19),
                    prefs.getInt("minute", 0),
                    prefs.getString("title", "Waktunya belajar bahasa Inggris"),
                    prefs.getString("body", "Lanjutkan perjalanan belajarmu di ARDYIL."));
        }
    }

    private static String safeMessage(Exception e) {
        String message = e.getMessage();
        return message == null || message.trim().isEmpty()
                ? e.getClass().getSimpleName() : message;
    }

    public final class ArdyilNativeBridge {
        @JavascriptInterface
        public void pickProfilePhoto() {
            runOnUiThread(MainActivity.this::openProfilePhotoPicker);
        }

        @JavascriptInterface
        public void requestApproximateLocation() {
            runOnUiThread(MainActivity.this::requestApproximateLocation);
        }

        @JavascriptInterface
        public void requestNotifications() {
            runOnUiThread(MainActivity.this::requestNotificationPermission);
        }

        @JavascriptInterface
        public void scheduleDailyNotification(int hour, int minute, String title, String body) {
            runOnUiThread(() -> MainActivity.this.scheduleDailyNotification(hour, minute, title, body));
        }

        @JavascriptInterface
        public void cancelDailyNotification() {
            runOnUiThread(MainActivity.this::cancelDailyNotification);
        }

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

        if (requestCode == REQUEST_WEB_CAMERA) {
            PermissionRequest request = pendingCameraRequest;
            pendingCameraRequest = null;
            boolean granted = grantResults.length > 0
                    && grantResults[0] == PackageManager.PERMISSION_GRANTED;
            if (request != null) {
                if (granted && !isFinishing() && !isDestroyed()) {
                    request.grant(new String[]{PermissionRequest.RESOURCE_VIDEO_CAPTURE});
                } else {
                    request.deny();
                    dispatchJs("ardyilNativeProfilePhotoError",
                            "Izin kamera belum diberikan. Kamu masih bisa memilih foto dari galeri.");
                }
            }
            return;
        }

        if (requestCode == REQUEST_APPROXIMATE_LOCATION) {
            boolean granted = grantResults.length > 0
                    && grantResults[0] == PackageManager.PERMISSION_GRANTED;
            if (granted) {
                findApproximateProfileArea();
            } else {
                dispatchJs("ardyilNativeApproximateLocationError",
                        "Izin lokasi perkiraan tidak diberikan. Daerah profil tetap bisa diisi manual.");
            }
            return;
        }

        if (requestCode == REQUEST_NOTIFICATIONS) {
            boolean granted = grantResults.length > 0
                    && grantResults[0] == PackageManager.PERMISSION_GRANTED;
            dispatchJs("ardyilNotificationPermissionResult", granted ? "granted" : "denied");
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
        if (requestCode == REQUEST_PROFILE_PHOTO) {
            if (resultCode == RESULT_OK && data != null) {
                processProfilePhoto(data.getData());
            }
            return;
        }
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
        // Stop camera preview, microphone recording, and speech when ARDYIL leaves the foreground.
        if (webView != null) {
            webView.evaluateJavascript("if(window.ardyilStopCameraCapture)window.ardyilStopCameraCapture();", null);
        }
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
        if (pendingCameraRequest != null) {
            pendingCameraRequest.deny();
            pendingCameraRequest = null;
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