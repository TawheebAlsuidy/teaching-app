package com.thaker.app;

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
