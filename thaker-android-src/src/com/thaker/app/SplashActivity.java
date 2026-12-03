package com.thaker.app;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.view.View;
import android.view.animation.OvershootInterpolator;

public class SplashActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_splash);
        FontUtil.applyArabicFont(this);

        View logo = findViewById(R.id.splash_logo_card);
        View title = findViewById(R.id.splash_title);
        View badge = findViewById(R.id.splash_badge);
        if (logo != null) {
            logo.setScaleX(0.7f);
            logo.setScaleY(0.7f);
            logo.setAlpha(0f);
            logo.animate().scaleX(1f).scaleY(1f).alpha(1f).setDuration(680)
                .setInterpolator(new OvershootInterpolator(1.2f)).start();
        }
        if (title != null) {
            title.setTranslationY(24f);
            title.setAlpha(0f);
            title.animate().translationY(0f).alpha(1f).setStartDelay(180).setDuration(550).start();
        }
        if (badge != null) {
            badge.setAlpha(0f);
            badge.animate().alpha(1f).setStartDelay(320).setDuration(500).start();
        }

        new Handler(Looper.getMainLooper()).postDelayed(() -> {
            Class<?> next = ThakerStore.isOnboarded(this) ? MainActivity.class : OnboardingActivity.class;
            startActivity(new Intent(this, next));
            overridePendingTransition(android.R.anim.fade_in, android.R.anim.fade_out);
            finish();
        }, 1450);
    }
}
