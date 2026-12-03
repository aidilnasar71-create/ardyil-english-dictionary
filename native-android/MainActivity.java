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
import android.graphics.Color;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.location.Address;
import android.location.Geocoder;
import android.location.Location;
import android.location.LocationListener;
import android.location.LocationManager;
import android.provider.MediaStore;
import android.provider.CalendarContract;
import android.provider.Settings;
import android.media.AudioAttributes;
import android.media.Ringtone;
import android.media.RingtoneManager;
import android.media.MediaRecorder;
import android.net.Uri;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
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
import java.util.List;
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
    private static final int REQUEST_NOTIFICATIONS = 7317;
    private static final int REQUEST_PROFILE_GALLERY = 7318;
    private static final int REQUEST_PROFILE_CAMERA = 7319;
    private static final int REQUEST_PROFILE_CAMERA_PERMISSION = 7320;
    private static final int REQUEST_PROFILE_LOCATION = 7321;
    private static final int REQUEST_REMINDER_SOUND = 7322;
    private static final int REQUEST_CALENDAR_EVENT = 7323;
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



    private void openProfileGallery() {
        try {
            Intent picker = new Intent(Intent.ACTION_OPEN_DOCUMENT);
            picker.addCategory(Intent.CATEGORY_OPENABLE);
            picker.setType("image/*");
            startActivityForResult(picker, REQUEST_PROFILE_GALLERY);
        } catch (Exception e) {
            dispatchJs("ardyilProfilePhotoError", "Galeri foto tidak tersedia: " + safeMessage(e));
        }
    }

    private void takeProfilePhoto() {
        if (Build.VERSION.SDK_INT >= 23
                && checkSelfPermission(Manifest.permission.CAMERA) != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[]{Manifest.permission.CAMERA},
                    REQUEST_PROFILE_CAMERA_PERMISSION);
            return;
        }
        launchProfileCamera();
    }

    private void launchProfileCamera() {
        try {
            Intent capture = new Intent(MediaStore.ACTION_IMAGE_CAPTURE);
            if (capture.resolveActivity(getPackageManager()) == null) {
                dispatchJs("ardyilProfilePhotoError", "Aplikasi kamera tidak ditemukan pada perangkat.");
                return;
            }
            // Camera preview is used for the avatar. Select the original in the gallery for higher resolution.
            startActivityForResult(capture, REQUEST_PROFILE_CAMERA);
        } catch (Exception e) {
            dispatchJs("ardyilProfilePhotoError", "Kamera belum dapat dibuka: " + safeMessage(e));
        }
    }

    private void requestProfileLocation() {
        if (Build.VERSION.SDK_INT >= 23
                && checkSelfPermission(Manifest.permission.ACCESS_COARSE_LOCATION)
                != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[]{Manifest.permission.ACCESS_COARSE_LOCATION},
                    REQUEST_PROFILE_LOCATION);
            return;
        }
        readProfileLocation();
    }

    private void readProfileLocation() {
        try {
            LocationManager manager = (LocationManager) getSystemService(Context.LOCATION_SERVICE);
            if (manager == null) {
                dispatchJs("ardyilProfileLocationResult", "Layanan lokasi tidak tersedia. Isi daerah asal secara manual.");
                return;
            }
            Location location = null;
            try { location = manager.getLastKnownLocation(LocationManager.NETWORK_PROVIDER); }
            catch (SecurityException ignored) {}
            if (location == null) {
                try { location = manager.getLastKnownLocation(LocationManager.PASSIVE_PROVIDER); }
                catch (SecurityException ignored) {}
            }
            if (location != null) {
                resolveProfileLocationName(location);
                return;
            }
            // Request one approximate network-based fix only after the student's explicit action.
            final boolean[] completed = {false};
            final LocationManager locationManager = manager;
            LocationListener listener = new LocationListener() {
                @Override public void onLocationChanged(Location freshLocation) {
                    if (completed[0]) return;
                    completed[0] = true;
                    locationManager.removeUpdates(this);
                    resolveProfileLocationName(freshLocation);
                }
                @Override public void onStatusChanged(String provider, int status, Bundle extras) {}
                @Override public void onProviderEnabled(String provider) {}
                @Override public void onProviderDisabled(String provider) {}
            };
            try {
                manager.requestSingleUpdate(LocationManager.NETWORK_PROVIDER, listener, Looper.getMainLooper());
                new Handler(Looper.getMainLooper()).postDelayed(() -> {
                    if (completed[0]) return;
                    completed[0] = true;
                    locationManager.removeUpdates(listener);
                    dispatchJs("ardyilProfileLocationResult",
                            "Lokasi perkiraan belum tersedia. Aktifkan layanan lokasi lalu coba lagi, atau isi daerah asal secara manual.");
                }, 15000L);
            } catch (Exception e) {
                dispatchJs("ardyilProfileLocationResult",
                        "Lokasi perkiraan belum tersedia. Isi daerah asal secara manual.");
            }
        } catch (Exception e) {
            dispatchJs("ardyilProfileLocationResult",
                    "Lokasi belum dapat dibaca. Kamu tetap bisa mengisi daerah asal secara manual.");
        }
    }

    private void resolveProfileLocationName(Location location) {
        try {
            Geocoder geocoder = new Geocoder(this, new Locale("id", "ID"));
            List<Address> addresses = geocoder.getFromLocation(
                    location.getLatitude(), location.getLongitude(), 1);
            if (addresses == null || addresses.isEmpty()) {
                dispatchJs("ardyilProfileLocationResult",
                        "Nama wilayah belum dapat dibaca. Isi daerah asal secara manual.");
                return;
            }
            Address address = addresses.get(0);
            String locality = address.getSubLocality();
            if (locality == null || locality.trim().isEmpty()) locality = address.getLocality();
            if (locality == null || locality.trim().isEmpty()) locality = address.getSubAdminArea();
            if (locality == null || locality.trim().isEmpty()) locality = address.getAdminArea();
            String result = locality == null ? "" : locality.trim();
            if (address.getAdminArea() != null && !address.getAdminArea().equals(result)) {
                result = result.isEmpty() ? address.getAdminArea() : result + ", " + address.getAdminArea();
            }
            String country = address.getCountryName();
            if (country != null && !country.trim().isEmpty()) result += ", " + country.trim();
            dispatchJs("ardyilProfileLocationResult",
                    result.isEmpty() ? "Nama wilayah belum ditemukan. Isi manual." : result);
        } catch (Exception e) {
            dispatchJs("ardyilProfileLocationResult",
                    "Nama wilayah belum dapat dibaca. Kamu tetap dapat mengisi daerah asal secara manual.");
        }
    }

    private void sendProfilePhoto(Bitmap source) {
        if (source == null || source.getWidth() < 1 || source.getHeight() < 1) {
            dispatchJs("ardyilProfilePhotoError", "Foto tidak dapat dibaca. Pilih foto lain.");
            return;
        }
        Bitmap square = null;
        Bitmap scaled = null;
        try {
            int side = Math.min(source.getWidth(), source.getHeight());
            int left = (source.getWidth() - side) / 2;
            int top = (source.getHeight() - side) / 2;
            square = Bitmap.createBitmap(source, left, top, side, side);
            scaled = Bitmap.createScaledBitmap(square, 512, 512, true);
            ByteArrayOutputStream output = new ByteArrayOutputStream();
            int quality = 84;
            scaled.compress(Bitmap.CompressFormat.JPEG, quality, output);
            while (output.size() > 360 * 1024 && quality > 56) {
                output.reset();
                quality -= 8;
                scaled.compress(Bitmap.CompressFormat.JPEG, quality, output);
            }
            if (output.size() > 420 * 1024) {
                Bitmap smaller = Bitmap.createScaledBitmap(scaled, 384, 384, true);
                output.reset();
                smaller.compress(Bitmap.CompressFormat.JPEG, 70, output);
                if (smaller != scaled) smaller.recycle();
            }
            String data = "data:image/jpeg;base64,"
                    + Base64.encodeToString(output.toByteArray(), Base64.NO_WRAP);
            dispatchJs("ardyilProfilePhotoResult", data);
        } catch (Exception e) {
            dispatchJs("ardyilProfilePhotoError", "Foto belum dapat diproses: " + safeMessage(e));
        } finally {
            if (scaled != null && scaled != source && !scaled.isRecycled()) scaled.recycle();
            if (square != null && square != source && square != scaled && !square.isRecycled()) square.recycle();
            if (source != null && !source.isRecycled()) source.recycle();
        }
    }

    private void readProfilePhoto(Uri uri) {
        if (uri == null) {
            dispatchJs("ardyilProfilePhotoError", "Foto tidak dipilih.");
            return;
        }
        try {
            BitmapFactory.Options bounds = new BitmapFactory.Options();
            bounds.inJustDecodeBounds = true;
            try (InputStream input = getContentResolver().openInputStream(uri)) {
                BitmapFactory.decodeStream(input, null, bounds);
            }
            if (bounds.outWidth < 1 || bounds.outHeight < 1) {
                throw new IllegalArgumentException("Format foto tidak dikenali.");
            }
            int sample = 1;
            while (Math.max(bounds.outWidth / sample, bounds.outHeight / sample) > 1600) sample *= 2;
            BitmapFactory.Options options = new BitmapFactory.Options();
            options.inSampleSize = sample;
            Bitmap bitmap;
            try (InputStream input = getContentResolver().openInputStream(uri)) {
                bitmap = BitmapFactory.decodeStream(input, null, options);
            }
            sendProfilePhoto(bitmap);
        } catch (Exception e) {
            dispatchJs("ardyilProfilePhotoError", "Foto dari galeri gagal dibuka: " + safeMessage(e));
        }
    }

    private void sendDevicePermissionStatus() {
        JSONObject status = new JSONObject();
        try {
            status.put("microphone", checkSelfPermission(Manifest.permission.RECORD_AUDIO)
                    == PackageManager.PERMISSION_GRANTED);
            status.put("camera", Build.VERSION.SDK_INT < 23
                    || checkSelfPermission(Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED);
            status.put("location", Build.VERSION.SDK_INT >= 23
                    && checkSelfPermission(Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED);
            status.put("notifications", notificationsAllowed(this));
        } catch (Exception ignored) {}
        dispatchJs("ardyilDevicePermissionStatusResult", status.toString());
    }

    private void openAppPermissionSettings() {
        try {
            Intent settings = new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS);
            settings.setData(Uri.fromParts("package", getPackageName(), null));
            startActivity(settings);
        } catch (Exception e) {
            dispatchJs("ardyilProfilePhotoError", "Setelan izin aplikasi tidak dapat dibuka: " + safeMessage(e));
        }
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

    private static Uri reminderSoundUri(Context context) {
        SharedPreferences prefs =
                context.getSharedPreferences(NOTIFICATION_PREFS, Context.MODE_PRIVATE);
        String saved = prefs.getString("sound_uri", null);
        if (saved != null) {
            if (saved.trim().isEmpty()) return null; // Learner explicitly chose silent.
            try { return Uri.parse(saved); } catch (Exception ignored) { return null; }
        }
        return RingtoneManager.getDefaultUri(RingtoneManager.TYPE_NOTIFICATION);
    }

    private static String notificationChannelId(Context context) {
        Uri sound = reminderSoundUri(context);
        int soundKey = sound == null ? 0 : sound.toString().hashCode();
        return NOTIFICATION_CHANNEL_ID + "_" + Integer.toHexString(soundKey);
    }

    private static void createNotificationChannel(Context context) {
        if (Build.VERSION.SDK_INT < 26) return;
        NotificationManager manager =
                (NotificationManager) context.getSystemService(Context.NOTIFICATION_SERVICE);
        if (manager == null) return;
        NotificationChannel channel = new NotificationChannel(
                notificationChannelId(context),
                "Pengingat belajar ARDYIL",
                NotificationManager.IMPORTANCE_DEFAULT);
        channel.setDescription("Pengingat harian untuk melanjutkan belajar bahasa Inggris.");
        Uri sound = reminderSoundUri(context);
        AudioAttributes attributes = new AudioAttributes.Builder()
                .setUsage(AudioAttributes.USAGE_NOTIFICATION)
                .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
                .build();
        channel.setSound(sound, attributes);
        manager.createNotificationChannel(channel);
    }

    private void pickReminderSound() {
        try {
            Intent pick = new Intent(RingtoneManager.ACTION_RINGTONE_PICKER);
            pick.putExtra(RingtoneManager.EXTRA_RINGTONE_TYPE, RingtoneManager.TYPE_NOTIFICATION);
            pick.putExtra(RingtoneManager.EXTRA_RINGTONE_SHOW_DEFAULT, true);
            pick.putExtra(RingtoneManager.EXTRA_RINGTONE_SHOW_SILENT, true);
            pick.putExtra(RingtoneManager.EXTRA_RINGTONE_TITLE, "Pilih nada pengingat ARDYIL");
            SharedPreferences prefs =
                    getSharedPreferences(NOTIFICATION_PREFS, MODE_PRIVATE);
            String existing = prefs.getString("sound_uri", null);
            if (existing != null && !existing.trim().isEmpty()) {
                pick.putExtra(RingtoneManager.EXTRA_RINGTONE_EXISTING_URI, Uri.parse(existing));
            }
            startActivityForResult(pick, REQUEST_REMINDER_SOUND);
        } catch (Exception e) {
            dispatchJs("ardyilReminderSoundResult", "Gagal membuka pemilih nada Android.");
        }
    }

    private void addCalendarEvent(String title, String description,
                                  long beginMillis, long endMillis) {
        if (beginMillis <= System.currentTimeMillis() || endMillis <= beginMillis) {
            dispatchJs("ardyilCalendarEventResult", "invalid");
            return;
        }
        try {
            Intent create = new Intent(Intent.ACTION_INSERT, CalendarContract.Events.CONTENT_URI);
            create.putExtra(CalendarContract.EXTRA_EVENT_BEGIN_TIME, beginMillis);
            create.putExtra(CalendarContract.EXTRA_EVENT_END_TIME, endMillis);
            create.putExtra(CalendarContract.Events.TITLE,
                    title == null || title.trim().isEmpty() ? "Jadwal belajar ARDYIL" : title.trim());
            create.putExtra(CalendarContract.Events.DESCRIPTION,
                    description == null ? "Sesi belajar bahasa Inggris melalui ARDYIL." : description);
            create.putExtra(CalendarContract.Events.AVAILABILITY, CalendarContract.Events.AVAILABILITY_BUSY);
            startActivityForResult(create, REQUEST_CALENDAR_EVENT);
        } catch (Exception e) {
            dispatchJs("ardyilCalendarEventResult", "unavailable");
        }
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
                ? new Notification.Builder(context, notificationChannelId(context))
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
                .setSound(Build.VERSION.SDK_INT < 26 ? reminderSoundUri(context) : null)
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
        public void openProfileGallery() {
            runOnUiThread(MainActivity.this::openProfileGallery);
        }

        @JavascriptInterface
        public void takeProfilePhoto() {
            runOnUiThread(MainActivity.this::takeProfilePhoto);
        }

        @JavascriptInterface
        public void getProfileLocation() {
            runOnUiThread(MainActivity.this::requestProfileLocation);
        }

        @JavascriptInterface
        public void getDevicePermissionStatus() {
            runOnUiThread(MainActivity.this::sendDevicePermissionStatus);
        }

        @JavascriptInterface
        public void openAppPermissionSettings() {
            runOnUiThread(MainActivity.this::openAppPermissionSettings);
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
        public void pickReminderSound() {
            runOnUiThread(MainActivity.this::pickReminderSound);
        }

        @JavascriptInterface
        public void addCalendarEvent(String title, String description,
                                     long beginMillis, long endMillis) {
            runOnUiThread(() -> MainActivity.this.addCalendarEvent(
                    title, description, beginMillis, endMillis));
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

        if (requestCode == REQUEST_PROFILE_CAMERA_PERMISSION) {
            boolean granted = grantResults.length > 0
                    && grantResults[0] == PackageManager.PERMISSION_GRANTED;
            if (granted) launchProfileCamera();
            else dispatchJs("ardyilProfilePhotoError", "Izin kamera belum diberikan. Foto tetap dapat dipilih dari galeri.");
            sendDevicePermissionStatus();
            return;
        }

        if (requestCode == REQUEST_PROFILE_LOCATION) {
            boolean granted = grantResults.length > 0
                    && grantResults[0] == PackageManager.PERMISSION_GRANTED;
            if (granted) readProfileLocation();
            else dispatchJs("ardyilProfileLocationResult",
                    "Izin lokasi tidak diberikan. Kamu tetap dapat mengisi daerah asal secara manual.");
            sendDevicePermissionStatus();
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
        if (requestCode == REQUEST_PROFILE_GALLERY) {
            if (resultCode == RESULT_OK && data != null && data.getData() != null) readProfilePhoto(data.getData());
            else dispatchJs("ardyilProfilePhotoError", "Pemilihan foto dibatalkan.");
            return;
        }
        if (requestCode == REQUEST_REMINDER_SOUND) {
            if (resultCode != RESULT_OK || data == null) {
                dispatchJs("ardyilReminderSoundResult", "Nada bawaan Android");
                return;
            }
            Uri picked = data.getParcelableExtra(RingtoneManager.EXTRA_RINGTONE_PICKED_URI);
            String label = "Tanpa suara";
            String stored = "";
            if (picked != null) {
                stored = picked.toString();
                try {
                    Ringtone ringtone = RingtoneManager.getRingtone(this, picked);
                    if (ringtone != null) label = ringtone.getTitle(this);
                    else label = "Nada pilihan Android";
                } catch (Exception ignored) {
                    label = "Nada pilihan Android";
                }
            }
            getSharedPreferences(NOTIFICATION_PREFS, MODE_PRIVATE).edit()
                    .putString("sound_uri", stored)
                    .putString("sound_label", label)
                    .apply();
            createNotificationChannel(this);
            dispatchJs("ardyilReminderSoundResult", label);
            return;
        }
        if (requestCode == REQUEST_CALENDAR_EVENT) {
            dispatchJs("ardyilCalendarEventResult",
                    resultCode == RESULT_OK ? "saved" : "cancelled");
            return;
        }
        if (requestCode == REQUEST_PROFILE_CAMERA) {
            Bitmap preview = resultCode == RESULT_OK && data != null && data.getExtras() != null
                    ? (Bitmap) data.getExtras().get("data") : null;
            if (preview != null) sendProfilePhoto(preview);
            else dispatchJs("ardyilProfilePhotoError", "Kamera tidak mengembalikan foto. Coba lagi atau pilih foto dari galeri.");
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