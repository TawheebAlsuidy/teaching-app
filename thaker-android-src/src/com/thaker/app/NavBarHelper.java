package com.thaker.app;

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
