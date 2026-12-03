package com.thaker.app;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;

public class SubjectActivity extends Activity {
    private SubjectCatalog.Info info;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeUtil.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_subject);
        FontUtil.applyArabicFont(this);

        String key = getIntent().getStringExtra("subject_key");
        info = SubjectCatalog.find(key);

        View btnBack = findViewById(R.id.btn_back_subject);
        if (btnBack != null) btnBack.setOnClickListener(v -> finish());

        TextView tvStage = findViewById(R.id.tv_subject_stage);
        TextView tvTitle = findViewById(R.id.tv_subject_title);
        ImageView ivCover = findViewById(R.id.iv_subject_cover);
        if (tvStage != null) tvStage.setText("sec".equals(info.stage) ? "الثالث الثانوي" : "الصف التاسع الأساسي");
        if (tvTitle != null) tvTitle.setText(info.title);
        if (ivCover != null) ivCover.setImageResource(info.coverRes);

        View btnBook = findViewById(R.id.btn_open_book);
        if (btnBook != null) btnBook.setOnClickListener(v -> SubjectCatalog.openTarget(this, info.isPdf() ? "pdf" : "html", info.bookTarget, info.title));

        View btnLab = findViewById(R.id.btn_open_lab);
        if (btnLab != null) {
            if (info.labFile != null) {
                btnLab.setVisibility(View.VISIBLE);
                btnLab.setOnClickListener(v -> SubjectCatalog.openTarget(this, "html", info.labFile, "مختبر " + info.title));
            } else {
                btnLab.setVisibility(View.GONE);
            }
        }

        View btnSummary = findViewById(R.id.btn_open_summary);
        if (btnSummary != null) btnSummary.setOnClickListener(v -> {
            Intent i = new Intent(this, SummaryActivity.class);
            i.putExtra("subject_key", info.key);
            startActivity(i);
        });

        View btnQuiz = findViewById(R.id.btn_start_quiz);
        if (btnQuiz != null) btnQuiz.setOnClickListener(v -> {
            Intent i = new Intent(this, QuizActivity.class);
            i.putExtra("subject_key", info.key);
            startActivity(i);
        });

        populateUnits();
        refreshMastery();
    }

    @Override
    protected void onResume() {
        super.onResume();
        refreshMastery();
    }

    private void refreshMastery() {
        int m = ThakerStore.getMastery(this, info.key);
        TextView tvPct = findViewById(R.id.tv_subject_progress_pct);
        ProgressBar pb = findViewById(R.id.pb_subject_mastery);
        if (tvPct != null) tvPct.setText("إتقان " + m + "%");
        if (pb != null) pb.setProgress(m);
    }

    private void populateUnits() {
        LinearLayout ll = findViewById(R.id.ll_units_container);
        if (ll == null) return;
        ll.removeAllViews();
        String[] units = SubjectCatalog.getUnits(info.key);
        float d = getResources().getDisplayMetrics().density;
        for (int i = 0; i < units.length; i++) {
            final int unitIdx = i + 1;
            LinearLayout row = new LinearLayout(this);
            row.setOrientation(LinearLayout.HORIZONTAL);
            row.setGravity(Gravity.CENTER_VERTICAL);
            row.setBackgroundResource(R.drawable.card_surface);
            row.setPadding((int)(14*d), (int)(13*d), (int)(14*d), (int)(13*d));
            LinearLayout.LayoutParams rlp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            rlp.bottomMargin = (int)(10 * d);
            row.setLayoutParams(rlp);

            TextView badge = new TextView(this);
            badge.setText(String.valueOf(unitIdx));
            badge.setTextSize(13);
            badge.setTypeface(FontUtil.getKufiBold(this));
            badge.setGravity(Gravity.CENTER);
            badge.setBackgroundResource(R.drawable.pill_mint);
            badge.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerMintText, 0xFF047857));
            badge.setLayoutParams(new LinearLayout.LayoutParams((int)(34*d), (int)(34*d)));
            row.addView(badge);

            TextView name = new TextView(this);
            name.setText("الوحدة " + unitIdx + ": " + units[i]);
            name.setTextSize(14);
            name.setTypeface(FontUtil.getKufiBold(this));
            name.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextPrimary, 0xFF0F172A));
            LinearLayout.LayoutParams nlp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
            nlp.setMarginStart((int)(12*d));
            name.setLayoutParams(nlp);
            row.addView(name);

            ImageView go = new ImageView(this);
            go.setImageResource(R.drawable.ic_chevron_left);
            go.setColorFilter(ThemeUtil.resolveColor(this, R.attr.thakerPrimary, 0xFF059669));
            go.setLayoutParams(new LinearLayout.LayoutParams((int)(20*d), (int)(20*d)));
            row.addView(go);

            row.setOnClickListener(v -> {
                if (info.isPdf()) {
                    Intent pi = new Intent(this, BookViewerActivity.class);
                    pi.putExtra("book_key", info.bookTarget.substring(4));
                    pi.putExtra("unit_num", unitIdx);
                    startActivity(pi);
                } else {
                    SubjectCatalog.openTarget(this, "html", info.bookTarget + "#unit=" + unitIdx, info.title);
                }
            });
            ll.addView(row);
        }
    }
}
