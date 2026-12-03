package com.thaker.app;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;
import android.widget.Toast;

public class ProgressActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeUtil.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_progress);
        FontUtil.applyArabicFont(this);

        View btnBack = findViewById(R.id.btn_back_progress);
        if (btnBack != null) btnBack.setOnClickListener(v -> finish());

        refreshStats();
    }

    @Override
    protected void onResume() {
        super.onResume();
        refreshStats();
    }

    private void refreshStats() {
        boolean isSec = "sec".equals(ThakerStore.getStage(this));
        String[] stageKeys = isSec ? SubjectCatalog.allSecKeys() : SubjectCatalog.allPrepKeys();
        int overall = ThakerStore.getOverallMastery(this, stageKeys);

        RingProgressView ring = findViewById(R.id.ring_overall);
        TextView tvRing = findViewById(R.id.tv_ring_pct);
        TextView tvQuizzes = findViewById(R.id.tv_stats_quizzes);
        TextView tvAcc = findViewById(R.id.tv_stats_accuracy);
        TextView tvStreak = findViewById(R.id.tv_stats_streak);

        if (ring != null) ring.setProgress(overall);
        if (tvRing != null) tvRing.setText(overall + "%");
        if (tvQuizzes != null) tvQuizzes.setText("الاختبارات المنجزة: " + ThakerStore.getQuizzesCount(this));
        if (tvAcc != null) tvAcc.setText("دقة الإجابات: " + ThakerStore.getOverallAccuracy(this) + "%");
        if (tvStreak != null) tvStreak.setText("سلسلة النشاط: " + ThakerStore.getStreak(this) + " يوم");

        renderWeekStrip();

        Button btnMist = findViewById(R.id.btn_review_mistakes);
        if (btnMist != null) {
            int mCnt = ThakerStore.getMistakes(this).length();
            btnMist.setText(mCnt == 0 ? "بنك الأخطاء فارغ — أحسنت!" : "مراجعة بنك الأخطاء (" + mCnt + " سؤال)");
            btnMist.setOnClickListener(v -> {
                if (ThakerStore.getMistakes(this).length() == 0) {
                    Toast.makeText(this, "لا توجد أخطاء مسجلة لمراجعتها!", Toast.LENGTH_SHORT).show();
                } else {
                    Intent i = new Intent(this, QuizActivity.class);
                    i.putExtra("mode", "mistakes");
                    startActivity(i);
                }
            });
        }

        LinearLayout llMastery = findViewById(R.id.ll_mastery_list);
        if (llMastery != null) {
            llMastery.removeAllViews();
            float d = getResources().getDisplayMetrics().density;
            for (final SubjectCatalog.Info info : SubjectCatalog.byStage(isSec ? "sec" : "prep")) {
                int m = ThakerStore.getMastery(this, info.key);
                LinearLayout row = new LinearLayout(this);
                row.setOrientation(LinearLayout.HORIZONTAL);
                row.setGravity(Gravity.CENTER_VERTICAL);
                row.setBackgroundResource(R.drawable.card_surface);
                row.setPadding((int)(12*d), (int)(11*d), (int)(12*d), (int)(11*d));
                LinearLayout.LayoutParams rlp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
                rlp.bottomMargin = (int)(9 * d);
                row.setLayoutParams(rlp);

                ImageView iv = new ImageView(this);
                iv.setImageResource(info.iconRes);
                iv.setLayoutParams(new LinearLayout.LayoutParams((int)(38*d), (int)(38*d)));
                row.addView(iv);

                LinearLayout mid = new LinearLayout(this);
                mid.setOrientation(LinearLayout.VERTICAL);
                LinearLayout.LayoutParams mlp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
                mlp.setMarginStart((int)(10*d));
                mid.setLayoutParams(mlp);

                LinearLayout top = new LinearLayout(this);
                top.setOrientation(LinearLayout.HORIZONTAL);
                TextView tName = new TextView(this);
                tName.setText(info.title);
                tName.setTextSize(14);
                tName.setTypeface(FontUtil.getKufiBold(this));
                tName.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextPrimary, 0xFF0F172A));
                tName.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
                top.addView(tName);

                TextView tPct = new TextView(this);
                tPct.setText(m + "%");
                tPct.setTextSize(13);
                tPct.setTypeface(FontUtil.getKufiBold(this));
                tPct.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerPrimary, 0xFF059669));
                top.addView(tPct);
                mid.addView(top);

                ProgressBar pb = new ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal);
                pb.setMax(100);
                pb.setProgress(m);
                pb.setProgressDrawable(getResources().getDrawable(R.drawable.progress_mini_emerald, getTheme()));
                LinearLayout.LayoutParams plp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, (int)(6*d));
                plp.topMargin = (int)(6*d);
                pb.setLayoutParams(plp);
                mid.addView(pb);
                row.addView(mid);

                row.setOnClickListener(v -> {
                    Intent i = new Intent(this, SubjectActivity.class);
                    i.putExtra("subject_key", info.key);
                    startActivity(i);
                });
                llMastery.addView(row);
            }
        }
    }

    private void renderWeekStrip() {
        LinearLayout ll = findViewById(R.id.ll_week_days);
        if (ll == null) return;
        ll.removeAllViews();
        boolean[] active = ThakerStore.getWeekActivityMask(this);
        String[] labels = { "-6", "-5", "-4", "-3", "-2", "أمس", "اليوم" };
        float d = getResources().getDisplayMetrics().density;
        for (int i = 0; i < 7; i++) {
            LinearLayout col = new LinearLayout(this);
            col.setOrientation(LinearLayout.VERTICAL);
            col.setGravity(Gravity.CENTER);
            col.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));

            ImageView badge = new ImageView(this);
            badge.setImageResource(R.drawable.ic_check);
            badge.setPadding((int)(7*d), (int)(7*d), (int)(7*d), (int)(7*d));
            badge.setBackgroundResource(active[i] ? R.drawable.bg_segment_active : R.drawable.pill_gray);
            badge.setColorFilter(active[i] ? 0xFFFFFFFF : ThemeUtil.resolveColor(this, R.attr.thakerTextMuted, 0xFF94A3B8));
            badge.setAlpha(active[i] ? 1f : 0.4f);
            badge.setLayoutParams(new LinearLayout.LayoutParams((int)(32*d), (int)(32*d)));
            col.addView(badge);

            TextView lbl = new TextView(this);
            lbl.setText(labels[i]);
            lbl.setTextSize(10);
            lbl.setTypeface(FontUtil.getSansMedium(this));
            lbl.setTextColor(ThemeUtil.resolveColor(this, active[i] ? R.attr.thakerPrimary : R.attr.thakerTextMuted, 0xFF64748B));
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.WRAP_CONTENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            lp.topMargin = (int)(4*d);
            lbl.setLayoutParams(lp);
            col.addView(lbl);
            ll.addView(col);
        }
    }
}
