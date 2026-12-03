package com.thaker.app;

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
