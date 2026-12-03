package com.thaker.app;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;
import org.json.JSONArray;
import org.json.JSONObject;

public class QuizActivity extends Activity {
    private String subjKey = "chem_12";
    private boolean mistakesMode = false;
    private JSONArray questions;
    private int idx = 0;
    private int score = 0;
    private boolean answered = false;
    private final String[] arLetters = { "أ", "ب", "ج", "د" };

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeUtil.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_quiz);
        FontUtil.applyArabicFont(this);

        View btnBack = findViewById(R.id.btn_back_quiz);
        if (btnBack != null) btnBack.setOnClickListener(v -> finish());

        subjKey = getIntent().getStringExtra("subject_key");
        if (subjKey == null || subjKey.isEmpty()) subjKey = "chem_12";
        mistakesMode = "mistakes".equals(getIntent().getStringExtra("mode"));

        SubjectCatalog.Info info = SubjectCatalog.find(subjKey);
        TextView tvSubj = findViewById(R.id.tv_quiz_subject);
        if (tvSubj != null) {
            tvSubj.setText(mistakesMode ? "مراجعة بنك الأخطاء" : ("اختبار " + info.title));
        }

        questions = mistakesMode ? ThakerStore.getMistakes(this) : SubjectCatalog.getQuestions(subjKey);
        if (questions == null || questions.length() == 0) {
            questions = SubjectCatalog.getQuestions(subjKey);
        }

        Button btnNext = findViewById(R.id.btn_next_q);
        if (btnNext != null) {
            btnNext.setOnClickListener(v -> {
                idx++;
                if (idx >= questions.length()) {
                    showFinalResultScreen();
                } else {
                    renderCurrentQuestion();
                }
            });
        }

        Button btnRetry = findViewById(R.id.btn_result_retry);
        if (btnRetry != null) btnRetry.setOnClickListener(v -> {
            idx = 0;
            score = 0;
            findViewById(R.id.ll_quiz_play).setVisibility(View.VISIBLE);
            findViewById(R.id.ll_quiz_result).setVisibility(View.GONE);
            renderCurrentQuestion();
        });

        Button btnDone = findViewById(R.id.btn_result_done);
        if (btnDone != null) btnDone.setOnClickListener(v -> finish());

        renderCurrentQuestion();
    }

    private void renderCurrentQuestion() {
        answered = false;
        View boxExplain = findViewById(R.id.box_explain);
        View btnNext = findViewById(R.id.btn_next_q);
        if (boxExplain != null) boxExplain.setVisibility(View.GONE);
        if (btnNext != null) btnNext.setVisibility(View.GONE);

        int total = Math.max(1, questions.length());
        TextView tvCnt = findViewById(R.id.tv_quiz_counter);
        TextView tvLiveScore = findViewById(R.id.tv_quiz_score_live);
        ProgressBar pb = findViewById(R.id.pb_quiz);
        if (tvCnt != null) tvCnt.setText("السؤال " + (idx + 1) + " من " + total);
        if (tvLiveScore != null) tvLiveScore.setText((score * 10) + " نقطة");
        if (pb != null) pb.setProgress(Math.round(((idx + 1) * 100f) / total));

        final JSONObject q = questions.optJSONObject(idx);
        if (q == null) return;

        TextView tvQ = findViewById(R.id.tv_question);
        if (tvQ != null) tvQ.setText(q.optString("q"));

        LinearLayout llOpts = findViewById(R.id.ll_options);
        if (llOpts == null) return;
        llOpts.removeAllViews();

        JSONArray opts = q.optJSONArray("opts");
        final int correctIdx = q.optInt("ans", 0);
        float d = getResources().getDisplayMetrics().density;

        for (int i = 0; opts != null && i < opts.length(); i++) {
            final int optIdx = i;
            LinearLayout row = new LinearLayout(this);
            row.setOrientation(LinearLayout.HORIZONTAL);
            row.setGravity(Gravity.CENTER_VERTICAL);
            row.setBackgroundResource(R.drawable.quiz_opt_idle);
            row.setPadding((int)(14*d), (int)(13*d), (int)(14*d), (int)(13*d));
            LinearLayout.LayoutParams rlp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            rlp.bottomMargin = (int)(10 * d);
            row.setLayoutParams(rlp);

            TextView letter = new TextView(this);
            letter.setText(i < arLetters.length ? arLetters[i] : String.valueOf(i + 1));
            letter.setTextSize(14);
            letter.setGravity(Gravity.CENTER);
            letter.setTypeface(FontUtil.getKufiBold(this));
            letter.setBackgroundResource(R.drawable.pill_gray);
            letter.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerPrimary, 0xFF059669));
            letter.setLayoutParams(new LinearLayout.LayoutParams((int)(34*d), (int)(34*d)));
            row.addView(letter);

            TextView optText = new TextView(this);
            optText.setText(opts.optString(i));
            optText.setTextSize(15);
            optText.setTypeface(FontUtil.getSansMedium(this));
            optText.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextPrimary, 0xFF0F172A));
            LinearLayout.LayoutParams olp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
            olp.setMarginStart((int)(12*d));
            optText.setLayoutParams(olp);
            row.addView(optText);

            row.setOnClickListener(v -> {
                if (answered) return;
                answered = true;
                boolean isRight = (optIdx == correctIdx);
                if (isRight) score++;
                else if (!mistakesMode) ThakerStore.saveMistake(this, q);

                for (int j = 0; j < llOpts.getChildCount(); j++) {
                    View child = llOpts.getChildAt(j);
                    if (j == correctIdx) {
                        child.setBackgroundResource(R.drawable.quiz_opt_right);
                    } else if (j == optIdx) {
                        child.setBackgroundResource(R.drawable.quiz_opt_wrong);
                    }
                }
                TextView tvLive = findViewById(R.id.tv_quiz_score_live);
                if (tvLive != null) tvLive.setText((score * 10) + " نقطة");

                TextView expTitle = findViewById(R.id.tv_explain_title);
                TextView expBody = findViewById(R.id.tv_explain_body);
                if (expTitle != null) expTitle.setText(isRight ? "إجابة صحيحة! أحسنت" : "تعلّم القاعدة الصحيحة");
                if (expBody != null) expBody.setText(q.optString("exp"));
                if (boxExplain != null) boxExplain.setVisibility(View.VISIBLE);
                if (btnNext != null) {
                    ((Button) btnNext).setText(idx + 1 >= questions.length() ? "عرض النتيجة النهائية" : "السؤال التالي");
                    btnNext.setVisibility(View.VISIBLE);
                }
            });
            llOpts.addView(row);
        }
    }

    private void showFinalResultScreen() {
        int total = Math.max(1, questions.length());
        int pct = Math.round((score * 100f) / total);
        if (!mistakesMode) {
            ThakerStore.recordQuizResult(this, subjKey, score, total);
        } else if (score == total) {
            ThakerStore.clearMistakes(this);
        }

        findViewById(R.id.ll_quiz_play).setVisibility(View.GONE);
        findViewById(R.id.ll_quiz_result).setVisibility(View.VISIBLE);

        RingProgressView ring = findViewById(R.id.ring_quiz_score);
        TextView tvPct = findViewById(R.id.tv_result_pct);
        TextView tvTitle = findViewById(R.id.tv_result_title);
        TextView tvSub = findViewById(R.id.tv_result_subtitle);
        TextView tvCor = findViewById(R.id.tv_result_correct);
        TextView tvWrg = findViewById(R.id.tv_result_wrong);
        Button btnMist = findViewById(R.id.btn_result_review_mistakes);

        if (ring != null) ring.setProgress(pct);
        if (tvPct != null) tvPct.setText(pct + "%");
        if (tvTitle != null) tvTitle.setText(pct >= 80 ? "ممتاز! تفوق باهر" : (pct >= 50 ? "أداء جيد! استمر بالتقدم" : "تحتاج مراجعة مركزة"));
        if (tvSub != null) tvSub.setText("حصلت على " + score + " من أصل " + total + " أسئلة صحيحة");
        if (tvCor != null) tvCor.setText(String.valueOf(score));
        if (tvWrg != null) tvWrg.setText(String.valueOf(total - score));

        if (btnMist != null) {
            int rem = ThakerStore.getMistakes(this).length();
            if (rem > 0 && !mistakesMode) {
                btnMist.setVisibility(View.VISIBLE);
                btnMist.setOnClickListener(v -> {
                    Intent i = new Intent(this, QuizActivity.class);
                    i.putExtra("mode", "mistakes");
                    startActivity(i);
                    finish();
                });
            } else {
                btnMist.setVisibility(View.GONE);
            }
        }
    }
}
