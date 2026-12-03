#!/usr/bin/env python3
"""
V2/V3 Core Java Sources Generator for Thaker (ذاكر).
Emits ThakerStore, FontUtil, ThemeUtil, RingProgressView, NavBarHelper,
SplashActivity, OnboardingActivity, LabActivity (Zero AndroidX, Pure API 24+).
"""
import os


def _w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")


def write_v2_core_java(base_dir):
    pkg = f"{base_dir}/src/com/thaker/app"

    # 1. ThakerStore.java (Persistent Offline Store + Weekly Streak + Bookmarks + Mistakes)
    _w(f"{pkg}/ThakerStore.java", '''package com.thaker.app;

import android.content.Context;
import android.content.SharedPreferences;
import org.json.JSONArray;
import org.json.JSONObject;
import java.text.SimpleDateFormat;
import java.util.Calendar;
import java.util.Date;
import java.util.Locale;

public class ThakerStore {
    private static final String PREF = "thaker_v3_store";

    private static SharedPreferences p(Context c) {
        return c.getSharedPreferences(PREF, Context.MODE_PRIVATE);
    }

    public static boolean isOnboarded(Context c) {
        return p(c).getBoolean("onboarded", false);
    }

    public static void saveProfile(Context c, String name, String stage, int days) {
        p(c).edit()
            .putBoolean("onboarded", true)
            .putString("student_name", name == null || name.trim().isEmpty() ? "بطل ذاكر" : name.trim())
            .putString("stage", stage == null ? "sec" : stage)
            .putInt("days_left", Math.max(1, days))
            .apply();
    }

    public static String getName(Context c) {
        return p(c).getString("student_name", "بطل ذاكر");
    }

    public static String getStage(Context c) {
        return p(c).getString("stage", "sec");
    }

    public static void setStage(Context c, String stage) {
        p(c).edit().putString("stage", stage).apply();
    }

    public static int getDaysLeft(Context c) {
        return p(c).getInt("days_left", 45);
    }

    public static void setDaysLeft(Context c, int days) {
        p(c).edit().putInt("days_left", Math.max(1, days)).apply();
    }

    public static boolean isDark(Context c) {
        return p(c).getBoolean("dark_mode", false);
    }

    public static void setDark(Context c, boolean dark) {
        p(c).edit().putBoolean("dark_mode", dark).apply();
    }

    public static int getDailyGoalTarget(Context c) {
        return p(c).getInt("daily_goal_target", 20);
    }

    public static void setDailyGoalTarget(Context c, int goal) {
        p(c).edit().putInt("daily_goal_target", Math.max(5, Math.min(200, goal))).apply();
    }

    private static String todayKey() {
        return new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(new Date());
    }

    public static int getDailySolvedToday(Context c) {
        SharedPreferences sp = p(c);
        String t = todayKey();
        if (!t.equals(sp.getString("daily_date", ""))) return 0;
        return sp.getInt("daily_solved", 0);
    }

    public static void incrementDailySolved(Context c, int delta) {
        SharedPreferences sp = p(c);
        String t = todayKey();
        int cur = t.equals(sp.getString("daily_date", "")) ? sp.getInt("daily_solved", 0) : 0;
        sp.edit().putString("daily_date", t).putInt("daily_solved", cur + Math.max(0, delta)).apply();
    }

    public static void recordDailyActivity(Context c) {
        try {
            SharedPreferences sp = p(c);
            String t = todayKey();
            String last = sp.getString("streak_last_date", "");
            int streak = sp.getInt("streak_count", 1);
            if (!t.equals(last)) {
                Calendar yest = Calendar.getInstance();
                yest.add(Calendar.DAY_OF_YEAR, -1);
                String yKey = new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(yest.getTime());
                if (yKey.equals(last)) streak += 1;
                else if (last.isEmpty()) streak = 1;
                else streak = 1;
                sp.edit().putString("streak_last_date", t).putInt("streak_count", streak).apply();
            }
            JSONArray arr = new JSONArray(sp.getString("active_dates_json", "[]"));
            boolean exists = false;
            for (int i = 0; i < arr.length(); i++) {
                if (t.equals(arr.optString(i))) { exists = true; break; }
            }
            if (!exists) {
                arr.put(t);
                while (arr.length() > 30) arr.remove(0);
                sp.edit().putString("active_dates_json", arr.toString()).apply();
            }
        } catch (Exception ignored) {}
    }

    public static boolean[] getWeekActivityMask(Context c) {
        boolean[] mask = new boolean[7];
        try {
            JSONArray arr = new JSONArray(p(c).getString("active_dates_json", "[]"));
            SimpleDateFormat fmt = new SimpleDateFormat("yyyy-MM-dd", Locale.US);
            Calendar cal = Calendar.getInstance();
            // Current week Saturday->Friday or last 7 days rolling
            for (int i = 0; i < 7; i++) {
                Calendar d = (Calendar) cal.clone();
                d.add(Calendar.DAY_OF_YEAR, -(6 - i));
                String key = fmt.format(d.getTime());
                for (int j = 0; j < arr.length(); j++) {
                    if (key.equals(arr.optString(j))) {
                        mask[i] = true;
                        break;
                    }
                }
            }
            mask[6] = true; // Today is always active once inside app
        } catch (Exception ignored) {
            mask[6] = true;
        }
        return mask;
    }

    public static int getStreak(Context c) {
        return Math.max(1, p(c).getInt("streak_count", 1));
    }

    public static void saveReadingProgress(Context c, String key, String title, String unitDesc,
                                           String openType, String openTarget, int pageOrUnit, int pct) {
        recordDailyActivity(c);
        SharedPreferences.Editor ed = p(c).edit();
        ed.putString("resume_key", key)
          .putString("resume_title", title)
          .putString("resume_desc", unitDesc)
          .putString("resume_type", openType)
          .putString("resume_target", openTarget)
          .putInt("resume_pct", Math.max(5, Math.min(100, pct)));
        int oldMastery = getMastery(c, key);
        if (pct > oldMastery) {
            ed.putInt("mastery_" + key, Math.min(100, pct));
        }
        ed.apply();
    }

    public static String[] getLastResume(Context c) {
        SharedPreferences sp = p(c);
        String defKey = "sec".equals(getStage(c)) ? "chem_12" : "sci_p1";
        String defTitle = "sec".equals(getStage(c)) ? "الكيمياء — الثالث الثانوي" : "العلوم (الجزء الأول) — تاسع";
        String defDesc = "sec".equals(getStage(c)) ? "افتح الكتاب التفاعلي ومختبر التفاعلات" : "ابدأ التصفح والملخصات الذكية";
        String defType = "sec".equals(getStage(c)) ? "html" : "pdf";
        String defTarget = "sec".equals(getStage(c)) ? "chemistry-12th-book.html" : "sci_p1";
        return new String[] {
            sp.getString("resume_key", defKey),
            sp.getString("resume_title", defTitle),
            sp.getString("resume_desc", defDesc),
            sp.getString("resume_type", defType),
            sp.getString("resume_target", defTarget),
            String.valueOf(sp.getInt("resume_pct", 15))
        };
    }

    public static int getMastery(Context c, String key) {
        return p(c).getInt("mastery_" + key, 0);
    }

    public static int getOverallMastery(Context c, String[] keys) {
        if (keys == null || keys.length == 0) return 0;
        int sum = 0;
        for (String k : keys) sum += getMastery(c, k);
        return Math.round(sum / (float) keys.length);
    }

    public static void recordQuizResult(Context c, String subjKey, int correct, int total) {
        recordDailyActivity(c);
        incrementDailySolved(c, total);
        SharedPreferences sp = p(c);
        int qCount = sp.getInt("quizzes_count", 0) + 1;
        int totC = sp.getInt("total_correct", 0) + correct;
        int totQ = sp.getInt("total_questions", 0) + Math.max(1, total);
        int scorePct = Math.round((correct * 100f) / Math.max(1, total));
        int prevM = getMastery(c, subjKey);
        int nextM = Math.max(prevM, Math.min(100, Math.max(scorePct, prevM + (correct * 5))));
        sp.edit()
            .putInt("quizzes_count", qCount)
            .putInt("total_correct", totC)
            .putInt("total_questions", totQ)
            .putInt("mastery_" + subjKey, nextM)
            .apply();
    }

    public static int getQuizzesCount(Context c) {
        return p(c).getInt("quizzes_count", 0);
    }

    public static int getOverallAccuracy(Context c) {
        int q = p(c).getInt("total_questions", 0);
        if (q == 0) return 0;
        return Math.round((p(c).getInt("total_correct", 0) * 100f) / q);
    }

    public static JSONArray getBookmarks(Context c) {
        try {
            return new JSONArray(p(c).getString("bookmarks_json", "[]"));
        } catch (Exception e) {
            return new JSONArray();
        }
    }

    public static boolean isBookmarkSaved(Context c, String target) {
        if (target == null) return false;
        JSONArray arr = getBookmarks(c);
        for (int i = 0; i < arr.length(); i++) {
            JSONObject o = arr.optJSONObject(i);
            if (o != null && target.equals(o.optString("target"))) return true;
        }
        return false;
    }

    public static boolean toggleBookmark(Context c, String title, String subtitle, String type, String target) {
        try {
            JSONArray arr = getBookmarks(c);
            JSONArray next = new JSONArray();
            boolean removed = false;
            for (int i = 0; i < arr.length(); i++) {
                JSONObject o = arr.optJSONObject(i);
                if (o != null && target.equals(o.optString("target"))) {
                    removed = true;
                } else if (o != null) {
                    next.put(o);
                }
            }
            if (!removed) {
                JSONObject item = new JSONObject();
                item.put("title", title);
                item.put("subtitle", subtitle);
                item.put("type", type);
                item.put("target", target);
                next.put(item);
            }
            p(c).edit().putString("bookmarks_json", next.toString()).apply();
            return !removed;
        } catch (Exception e) {
            return false;
        }
    }

    public static void addBookmark(Context c, String title, String subtitle, String type, String target) {
        if (!isBookmarkSaved(c, target)) {
            toggleBookmark(c, title, subtitle, type, target);
        }
    }

    public static void removeBookmark(Context c, int index) {
        try {
            JSONArray arr = getBookmarks(c);
            if (index >= 0 && index < arr.length()) {
                arr.remove(index);
                p(c).edit().putString("bookmarks_json", arr.toString()).apply();
            }
        } catch (Exception ignored) {}
    }

    public static JSONArray getMistakes(Context c) {
        try {
            return new JSONArray(p(c).getString("mistakes_json", "[]"));
        } catch (Exception e) {
            return new JSONArray();
        }
    }

    public static void saveMistake(Context c, JSONObject qObj) {
        try {
            JSONArray arr = getMistakes(c);
            String qText = qObj.optString("q");
            for (int i = 0; i < arr.length(); i++) {
                JSONObject ex = arr.optJSONObject(i);
                if (ex != null && qText.equals(ex.optString("q"))) return;
            }
            arr.put(qObj);
            while (arr.length() > 40) arr.remove(0);
            p(c).edit().putString("mistakes_json", arr.toString()).apply();
        } catch (Exception ignored) {}
    }

    public static void clearMistakes(Context c) {
        p(c).edit().putString("mistakes_json", "[]").apply();
    }

    public static void resetProgressOnly(Context c) {
        SharedPreferences sp = p(c);
        SharedPreferences.Editor ed = sp.edit();
        for (String k : sp.getAll().keySet()) {
            if (k.startsWith("mastery_") || k.startsWith("resume_") ||
                k.equals("quizzes_count") || k.equals("total_correct") ||
                k.equals("total_questions") || k.equals("mistakes_json") ||
                k.equals("bookmarks_json") || k.equals("daily_solved")) {
                ed.remove(k);
            }
        }
        ed.apply();
    }
}
''')

    # 2. FontUtil.java (Loads Bundled NotoKufiArabic & NotoSansArabic cleanly across Pure API 24+)
    _w(f"{pkg}/FontUtil.java", '''package com.thaker.app;

import android.app.Activity;
import android.content.Context;
import android.graphics.Typeface;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;

public class FontUtil {
    private static Typeface kufiBold;
    private static Typeface sansMedium;

    public static Typeface getKufiBold(Context c) {
        if (kufiBold == null) {
            try {
                kufiBold = Typeface.createFromAsset(c.getAssets(), "fonts/NotoKufiArabic-Bold.ttf");
            } catch (Exception e) {
                kufiBold = Typeface.DEFAULT_BOLD;
            }
        }
        return kufiBold;
    }

    public static Typeface getSansMedium(Context c) {
        if (sansMedium == null) {
            try {
                sansMedium = Typeface.createFromAsset(c.getAssets(), "fonts/NotoSansArabic-Medium.ttf");
            } catch (Exception e) {
                sansMedium = Typeface.DEFAULT;
            }
        }
        return sansMedium;
    }

    public static void applyArabicFont(Activity act) {
        View root = act.findViewById(android.R.id.content);
        if (root != null) applyArabicFont(act, root);
    }

    public static void applyArabicFont(Context c, View view) {
        if (view == null) return;
        Typeface boldTf = getKufiBold(c);
        Typeface regTf = getSansMedium(c);
        applyRecursive(view, boldTf, regTf);
    }

    private static void applyRecursive(View v, Typeface boldTf, Typeface regTf) {
        if (v instanceof Button || v instanceof EditText) {
            ((TextView) v).setTypeface(v instanceof Button ? boldTf : regTf);
        } else if (v instanceof TextView) {
            TextView tv = (TextView) v;
            Typeface cur = tv.getTypeface();
            boolean isBold = cur != null && cur.isBold();
            tv.setTypeface(isBold ? boldTf : regTf);
        }
        if (v instanceof ViewGroup) {
            ViewGroup vg = (ViewGroup) v;
            for (int i = 0; i < vg.getChildCount(); i++) {
                applyRecursive(vg.getChildAt(i), boldTf, regTf);
            }
        }
    }
}
''')

    # 3. ThemeUtil.java
    _w(f"{pkg}/ThemeUtil.java", '''package com.thaker.app;

import android.app.Activity;
import android.content.Context;
import android.util.TypedValue;

public class ThemeUtil {
    public static void apply(Activity act) {
        act.setTheme(ThakerStore.isDark(act) ? R.style.AppTheme_Dark : R.style.AppTheme);
    }

    public static int resolveColor(Context c, int attrId, int fallbackColor) {
        try {
            TypedValue tv = new TypedValue();
            if (c.getTheme().resolveAttribute(attrId, tv, true)) {
                return tv.data;
            }
        } catch (Exception ignored) {}
        return fallbackColor;
    }
}
''')

    # 4. RingProgressView.java (Smooth Animated Emerald Gradient Ring)
    _w(f"{pkg}/RingProgressView.java", '''package com.thaker.app;

import android.animation.ValueAnimator;
import android.content.Context;
import android.graphics.Canvas;
import android.graphics.LinearGradient;
import android.graphics.Paint;
import android.graphics.RectF;
import android.graphics.Shader;
import android.util.AttributeSet;
import android.view.View;
import android.view.animation.DecelerateInterpolator;

public class RingProgressView extends View {
    private float targetPct = 0f;
    private float curPct = 0f;
    private final Paint trackPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint arcPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final RectF oval = new RectF();
    private LinearGradient grad;

    public RingProgressView(Context c) { super(c); init(c); }
    public RingProgressView(Context c, AttributeSet a) { super(c, a); init(c); }
    public RingProgressView(Context c, AttributeSet a, int d) { super(c, a, d); init(c); }

    private void init(Context c) {
        float sw = 12f * getResources().getDisplayMetrics().density;
        trackPaint.setStyle(Paint.Style.STROKE);
        trackPaint.setStrokeWidth(sw);
        trackPaint.setColor(ThemeUtil.resolveColor(c, R.attr.thakerRingTrack, 0xFFE2EFE9));

        arcPaint.setStyle(Paint.Style.STROKE);
        arcPaint.setStrokeWidth(sw);
        arcPaint.setStrokeCap(Paint.Cap.ROUND);
        arcPaint.setColor(0xFF059669);
    }

    public void setProgress(int pct) {
        targetPct = Math.max(0f, Math.min(100f, pct));
        ValueAnimator anim = ValueAnimator.ofFloat(0f, targetPct);
        anim.setDuration(850);
        anim.setInterpolator(new DecelerateInterpolator());
        anim.addUpdateListener(a -> {
            curPct = (float) a.getAnimatedValue();
            invalidate();
        });
        anim.start();
    }

    @Override
    protected void onSizeChanged(int w, int h, int oldw, int oldh) {
        super.onSizeChanged(w, h, oldw, oldh);
        if (w > 0 && h > 0) {
            grad = new LinearGradient(0, 0, w, h, 0xFF34D399, 0xFF059669, Shader.TileMode.CLAMP);
            arcPaint.setShader(grad);
        }
    }

    @Override
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        float pad = trackPaint.getStrokeWidth() * 0.75f;
        oval.set(pad, pad, getWidth() - pad, getHeight() - pad);
        canvas.drawOval(oval, trackPaint);
        float sweep = (curPct / 100f) * 360f;
        if (sweep > 0.5f) {
            canvas.drawArc(oval, -90f, sweep, false, arcPaint);
        }
    }
}
''')

    # 5. NavBarHelper.java (Crisp Vector Icon Tinting + Raised Glowing Center Home Circle)
    _w(f"{pkg}/NavBarHelper.java", '''package com.thaker.app;

import android.app.Activity;
import android.graphics.Color;
import android.view.View;
import android.widget.ImageView;
import android.widget.TextView;

public class NavBarHelper {
    public interface TabListener {
        void onTabSelected(int tabId);
    }

    public static void setup(final Activity act, final int activeId, final TabListener listener) {
        int[] containerIds = { R.id.nav_home, R.id.nav_subjects, R.id.nav_library, R.id.nav_bookmarks, R.id.nav_settings };
        for (final int id : containerIds) {
            View v = act.findViewById(id);
            if (v != null) {
                v.setOnClickListener(view -> listener.onTabSelected(id));
            }
        }
        updateActive(act, activeId);
    }

    public static void updateActive(Activity act, int activeId) {
        int activeColor = ThemeUtil.resolveColor(act, R.attr.thakerPrimary, 0xFF059669);
        int mutedColor = ThemeUtil.resolveColor(act, R.attr.thakerTextMuted, 0xFF64748B);

        int[][] sideTabs = {
            { R.id.nav_subjects, R.id.nav_subjects_icon, R.id.nav_subjects_lbl, R.id.nav_subjects_dot },
            { R.id.nav_library, R.id.nav_library_icon, R.id.nav_library_lbl, R.id.nav_library_dot },
            { R.id.nav_bookmarks, R.id.nav_bookmarks_icon, R.id.nav_bookmarks_lbl, R.id.nav_bookmarks_dot },
            { R.id.nav_settings, R.id.nav_settings_icon, R.id.nav_settings_lbl, R.id.nav_settings_dot }
        };

        for (int[] row : sideTabs) {
            boolean isAct = (row[0] == activeId);
            View tab = act.findViewById(row[0]);
            ImageView ic = act.findViewById(row[1]);
            TextView lbl = act.findViewById(row[2]);
            View dot = act.findViewById(row[3]);
            if (tab != null) tab.setBackgroundResource(isAct ? R.drawable.nav_active_pill : 0);
            if (ic != null) ic.setColorFilter(isAct ? activeColor : mutedColor);
            if (lbl != null) lbl.setTextColor(isAct ? activeColor : mutedColor);
            if (dot != null) dot.setVisibility(isAct ? View.VISIBLE : View.INVISIBLE);
        }

        View homeBtn = act.findViewById(R.id.nav_home);
        if (homeBtn != null) {
            boolean homeAct = (activeId == R.id.nav_home);
            homeBtn.animate().scaleX(homeAct ? 1.06f : 0.96f).scaleY(homeAct ? 1.06f : 0.96f).setDuration(180).start();
            ImageView hIc = act.findViewById(R.id.nav_home_icon);
            TextView hLb = act.findViewById(R.id.nav_home_lbl);
            if (hIc != null) hIc.setColorFilter(Color.WHITE);
            if (hLb != null) hLb.setTextColor(Color.WHITE);
        }
    }
}
''')

    # 6. SplashActivity.java
    _w(f"{pkg}/SplashActivity.java", '''package com.thaker.app;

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
''')

    # 7. OnboardingActivity.java
    _w(f"{pkg}/OnboardingActivity.java", '''package com.thaker.app;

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
''')

    # 8. LabActivity.java (Full Asset Key Mapping Across ALL 14+ Books & 3D Labs + Native JS Bridge)
    _w(f"{pkg}/LabActivity.java", '''package com.thaker.app;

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
''')
    print("✓ Wrote V2/V3 Core Java sources (ThakerStore, FontUtil, ThemeUtil, RingProgressView, NavBarHelper, Splash, Onboarding, LabActivity).")
