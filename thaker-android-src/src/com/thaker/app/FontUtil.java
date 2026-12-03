package com.thaker.app;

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
