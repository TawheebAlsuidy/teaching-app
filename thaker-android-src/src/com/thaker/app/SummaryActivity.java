package com.thaker.app;

import android.app.Activity;
import android.graphics.drawable.GradientDrawable;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.TextView;

public class SummaryActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeUtil.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_summary);
        FontUtil.applyArabicFont(this);

        String key = getIntent().getStringExtra("subject_key");
        final SubjectCatalog.Info info = SubjectCatalog.find(key);

        View btnBack = findViewById(R.id.btn_back_summary);
        if (btnBack != null) btnBack.setOnClickListener(v -> finish());

        TextView tvTitle = findViewById(R.id.tv_summary_title);
        ImageView ivCover = findViewById(R.id.iv_summary_cover);
        View btnBook = findViewById(R.id.btn_summary_open_book);
        if (tvTitle != null) tvTitle.setText("ملخصات " + info.title);
        if (ivCover != null) ivCover.setImageResource(info.coverRes);
        if (btnBook != null) btnBook.setOnClickListener(v -> SubjectCatalog.openTarget(this, info.isPdf() ? "pdf" : "html", info.bookTarget, info.title));

        LinearLayout ll = findViewById(R.id.ll_summary_cards);
        if (ll != null) {
            String[][] cards = SubjectCatalog.getSummaryCards(info.key);
            float d = getResources().getDisplayMetrics().density;
            int[] barColors = { 0xFF059669, 0xFF0284C7, 0xFFD97706, 0xFF7C3AED };
            for (int i = 0; i < cards.length; i++) {
                LinearLayout card = new LinearLayout(this);
                card.setOrientation(LinearLayout.HORIZONTAL);
                card.setBackgroundResource(R.drawable.card_surface);
                card.setPadding((int)(14*d), (int)(14*d), (int)(14*d), (int)(14*d));
                card.setElevation(2 * d);
                LinearLayout.LayoutParams clp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
                clp.bottomMargin = (int)(12 * d);
                card.setLayoutParams(clp);

                // Smooth rounded vertical accent bar inside card padding (no clipping edge artifacts)
                View bar = new View(this);
                GradientDrawable gd = new GradientDrawable();
                gd.setColor(barColors[i % barColors.length]);
                gd.setCornerRadius(6 * d);
                bar.setBackground(gd);
                bar.setLayoutParams(new LinearLayout.LayoutParams((int)(5 * d), LinearLayout.LayoutParams.MATCH_PARENT));
                card.addView(bar);

                LinearLayout body = new LinearLayout(this);
                body.setOrientation(LinearLayout.VERTICAL);
                LinearLayout.LayoutParams blp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
                blp.setMarginStart((int)(12 * d));
                body.setLayoutParams(blp);

                TextView t1 = new TextView(this);
                t1.setText(cards[i][0]);
                t1.setTextSize(16);
                t1.setTypeface(FontUtil.getKufiBold(this));
                t1.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerPrimary, 0xFF059669));
                body.addView(t1);

                TextView t2 = new TextView(this);
                t2.setText(cards[i][1]);
                t2.setTextSize(14);
                t2.setLineSpacing(5 * d, 1f);
                t2.setTypeface(FontUtil.getSansMedium(this));
                t2.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextPrimary, 0xFF0F172A));
                LinearLayout.LayoutParams t2lp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
                t2lp.topMargin = (int)(6 * d);
                t2.setLayoutParams(t2lp);
                body.addView(t2);

                card.addView(body);
                ll.addView(card);
            }
        }
    }
}
