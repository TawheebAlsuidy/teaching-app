package com.thaker.app;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;

public class OnboardingActivity extends Activity {
    private String selectedStage = "sec";

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeUtil.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_onboarding);
        FontUtil.applyArabicFont(this);

        final EditText etName = findViewById(R.id.et_name);
        final EditText etDays = findViewById(R.id.et_days);
        final View btnSec = findViewById(R.id.btn_stage_sec);
        final View btnPrep = findViewById(R.id.btn_stage_prep);
        Button btnStart = findViewById(R.id.btn_finish_onboarding);

        btnSec.setOnClickListener(v -> {
            selectedStage = "sec";
            btnSec.setBackgroundResource(R.drawable.card_featured_emerald);
            btnPrep.setBackgroundResource(R.drawable.card_surface);
        });

        btnPrep.setOnClickListener(v -> {
            selectedStage = "prep";
            btnPrep.setBackgroundResource(R.drawable.card_featured_emerald);
            btnSec.setBackgroundResource(R.drawable.card_surface);
        });

        int[] chipIds = { R.id.chip_days_15, R.id.chip_days_30, R.id.chip_days_60, R.id.chip_days_90 };
        final int[] chipVals = { 15, 30, 60, 90 };
        for (int i = 0; i < chipIds.length; i++) {
            final int idx = i;
            TextView tv = findViewById(chipIds[i]);
            if (tv != null) {
                tv.setOnClickListener(v -> {
                    etDays.setText(String.valueOf(chipVals[idx]));
                    for (int id : chipIds) {
                        TextView o = findViewById(id);
                        if (o != null) {
                            o.setBackgroundResource(id == chipIds[idx] ? R.drawable.pill_mint : R.drawable.pill_gray);
                            o.setTextColor(ThemeUtil.resolveColor(this,
                                id == chipIds[idx] ? R.attr.thakerPrimary : R.attr.thakerTextPrimary, 0xFF059669));
                        }
                    }
                });
            }
        }

        btnStart.setOnClickListener(v -> {
            String nm = etName.getText().toString().trim();
            int days = 45;
            try {
                days = Integer.parseInt(etDays.getText().toString().trim());
            } catch (Exception ignored) {}
            ThakerStore.saveProfile(this, nm, selectedStage, days);
            startActivity(new Intent(this, MainActivity.class));
            finish();
        });
    }
}
