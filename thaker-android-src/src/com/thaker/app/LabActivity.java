package com.thaker.app;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.webkit.JavascriptInterface;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.ImageButton;
import android.widget.ProgressBar;
import android.widget.TextView;
import android.widget.Toast;

public class LabActivity extends Activity {
    private WebView web;
    private String currentAsset = "chemistry-12th-book.html";

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeUtil.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_lab);
        FontUtil.applyArabicFont(this);

        currentAsset = getIntent().getStringExtra("asset_file");
        if (currentAsset == null || currentAsset.isEmpty()) currentAsset = "chemistry-12th-book.html";
        String customTitle = getIntent().getStringExtra("title");

        TextView tvTitle = findViewById(R.id.tv_lab_title);
        if (tvTitle != null) {
            tvTitle.setText(customTitle != null && !customTitle.isEmpty() ? customTitle : getBookTitleForAsset(currentAsset));
        }

        ImageButton btnBack = findViewById(R.id.btn_back_lab);
        if (btnBack != null) btnBack.setOnClickListener(v -> finish());

        ImageButton btnReload = findViewById(R.id.btn_lab_reload);
        final ProgressBar pb = findViewById(R.id.lab_progress);

        web = findViewById(R.id.lab_webview);
        WebSettings ws = web.getSettings();
        ws.setJavaScriptEnabled(true);
        ws.setDomStorageEnabled(true);
        ws.setAllowFileAccess(true);
        ws.setAllowFileAccessFromFileURLs(true);
        ws.setAllowUniversalAccessFromFileURLs(true);
        ws.setBuiltInZoomControls(true);
        ws.setDisplayZoomControls(false);

        web.addJavascriptInterface(new ThakerWebBridge(), "ThakerAndroid");
        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onProgressChanged(WebView view, int newProgress) {
                if (pb != null) {
                    pb.setVisibility(newProgress < 100 ? View.VISIBLE : View.GONE);
                }
            }
        });
        web.setWebViewClient(new WebViewClient() {
            @Override
            public void onPageFinished(WebView view, String url) {
                if (pb != null) pb.setVisibility(View.GONE);
                String k = assetToKey(currentAsset);
                String t = getBookTitleForAsset(currentAsset);
                ThakerStore.saveReadingProgress(LabActivity.this, k, t, "مفتوح حالياً للتصفح التفاعلي", "html", currentAsset, 1, Math.max(15, ThakerStore.getMastery(LabActivity.this, k)));
            }
        });

        if (btnReload != null) btnReload.setOnClickListener(v -> web.reload());

        String url = "file:///android_asset/" + currentAsset;
        web.loadUrl(url);
    }

    public class ThakerWebBridge {
        @JavascriptInterface
        public void saveBookmark(String title, String subtitle, String targetFile) {
            runOnUiThread(() -> {
                ThakerStore.addBookmark(LabActivity.this, title, subtitle, "html", targetFile != null && !targetFile.isEmpty() ? targetFile : currentAsset);
                Toast.makeText(LabActivity.this, "تم الحفظ في المحفوظات", Toast.LENGTH_SHORT).show();
            });
        }
    }

    public static String assetToKey(String asset) {
        if (asset == null) return "chem_12";
        if (asset.contains("chem-lab")) return "chem_lab";
        if (asset.contains("chemistry")) return "chem_12";
        if (asset.contains("physics-12th-lab")) return "physics_lab";
        if (asset.contains("physics")) return "physics";
        if (asset.contains("biology-12th-lab")) return "bio_lab";
        if (asset.contains("biology")) return "bio";
        if (asset.contains("math-12th-lab")) return "math_lab";
        if (asset.contains("math-12th")) return "math12";
        if (asset.contains("arabic-literature")) return "lit";
        if (asset.contains("arabic-reading")) return "reading";
        if (asset.contains("arabic-grammar")) return "grammar";
        if (asset.contains("quran")) return "quran";
        if (asset.contains("iman")) return "iman";
        if (asset.contains("hadith")) return "hadith";
        if (asset.contains("fikh")) return "fikh";
        if (asset.contains("sirah")) return "sirah";
        return "chem_12";
    }

    public static String getBookTitleForAsset(String asset) {
        if (asset == null) return "الكتاب التفاعلي";
        if (asset.contains("chem-lab")) return "مختبر الكيمياء ثلاثي الأبعاد";
        if (asset.contains("chemistry")) return "الكيمياء — الثالث الثانوي";
        if (asset.contains("physics-12th-lab")) return "مختبر الفيزياء ثلاثي الأبعاد";
        if (asset.contains("physics")) return "الفيزياء — الثالث الثانوي";
        if (asset.contains("biology-12th-lab")) return "مختبر الأحياء ثلاثي الأبعاد";
        if (asset.contains("biology")) return "الأحياء — الثالث الثانوي";
        if (asset.contains("math-12th-lab")) return "مختبر الرياضيات ثلاثي الأبعاد";
        if (asset.contains("math-12th")) return "الرياضيات — الثالث الثانوي";
        if (asset.contains("arabic-literature")) return "الأدب والنصوص — الثالث الثانوي";
        if (asset.contains("arabic-reading")) return "القراءة — الثالث الثانوي";
        if (asset.contains("arabic-grammar")) return "النحو والصرف — الثالث الثانوي";
        if (asset.contains("quran")) return "القرآن الكريم — الثالث الثانوي";
        if (asset.contains("iman")) return "الإيمان — الثالث الثانوي";
        if (asset.contains("hadith")) return "الحديث الشريف — الثالث الثانوي";
        if (asset.contains("fikh")) return "الفقه الإسلامي — الثالث الثانوي";
        if (asset.contains("sirah")) return "السيرة النبوية — الثالث الثانوي";
        return "الكتاب التفاعلي";
    }

    @Override
    public void onBackPressed() {
        if (web != null && web.canGoBack()) web.goBack();
        else super.onBackPressed();
    }
}
