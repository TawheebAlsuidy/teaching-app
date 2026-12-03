#!/usr/bin/env python3
"""
V2/V3 Flagship Android Resources Generator for Thaker (ذاكر).
Produces Luminous Emerald Light & Obsidian Emerald Dark themes, crisp vector icons,
sculpted gradients, and all 11 layouts (Zero AndroidX, Pure API 24+).
"""
import os


def _w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")


def write_v2_resources(base_dir):
    res = f"{base_dir}/res"

    # =========================================================================
    # 1. VALUES: STRINGS, ATTRS, COLORS, STYLES
    # =========================================================================
    _w(f"{res}/values/strings.xml", '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">ذاكر</string>
    <string name="app_tagline">منصتك التفاعلية الذكية للتفوق الدراسي</string>
    <string name="nav_home">الرئيسية</string>
    <string name="nav_subjects">المواد</string>
    <string name="nav_library">المكتبة</string>
    <string name="nav_bookmarks">المحفوظات</string>
    <string name="nav_settings">الإعدادات</string>
</resources>''')

    _w(f"{res}/values/attrs.xml", '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <attr name="thakerBg" format="color" />
    <attr name="thakerSurface" format="color" />
    <attr name="thakerSurfaceAlt" format="color" />
    <attr name="thakerSurfaceElevated" format="color" />
    <attr name="thakerPrimary" format="color" />
    <attr name="thakerPrimaryDark" format="color" />
    <attr name="thakerPrimaryLight" format="color" />
    <attr name="thakerPrimaryTint" format="color" />
    <attr name="thakerPrimaryBorder" format="color" />
    <attr name="thakerTextPrimary" format="color" />
    <attr name="thakerTextSecondary" format="color" />
    <attr name="thakerTextMuted" format="color" />
    <attr name="thakerStroke" format="color" />
    <attr name="thakerHeaderBg" format="color" />
    <attr name="thakerDockBg" format="color" />
    <attr name="thakerCreamTint" format="color" />
    <attr name="thakerCreamStroke" format="color" />
    <attr name="thakerGoldText" format="color" />
    <attr name="thakerBlueTint" format="color" />
    <attr name="thakerBlueText" format="color" />
    <attr name="thakerRoseTint" format="color" />
    <attr name="thakerRoseText" format="color" />
    <attr name="thakerMintTint" format="color" />
    <attr name="thakerMintText" format="color" />
    <attr name="thakerQuizRightBg" format="color" />
    <attr name="thakerQuizRightStroke" format="color" />
    <attr name="thakerQuizWrongBg" format="color" />
    <attr name="thakerQuizWrongStroke" format="color" />
    <attr name="thakerSegmentTrack" format="color" />
    <attr name="thakerRingTrack" format="color" />
</resources>''')

    _w(f"{res}/values/colors.xml", '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <!-- Emerald Core Scale -->
    <color name="emerald_50">#ECFDF5</color>
    <color name="emerald_100">#D1FAE5</color>
    <color name="emerald_200">#A7F3D0</color>
    <color name="emerald_300">#6EE7B7</color>
    <color name="emerald_400">#34D399</color>
    <color name="emerald_500">#10B981</color>
    <color name="emerald_600">#059669</color>
    <color name="emerald_700">#047857</color>
    <color name="emerald_800">#065F46</color>
    <color name="emerald_900">#064E3B</color>
    <color name="emerald_950">#022C22</color>

    <!-- Accents & Status -->
    <color name="gold_50">#FFFBEB</color>
    <color name="gold_200">#FDE68A</color>
    <color name="gold_500">#F59E0B</color>
    <color name="gold_700">#B45309</color>
    <color name="sky_50">#EFF6FF</color>
    <color name="sky_700">#0369A1</color>
    <color name="rose_50">#FFF1F2</color>
    <color name="rose_500">#EF4444</color>
    <color name="rose_700">#BE123C</color>

    <!-- Light Theme Surfaces -->
    <color name="bg_light">#F4FBF7</color>
    <color name="surface_light">#FFFFFF</color>
    <color name="surface_alt_light">#ECFDF5</color>
    <color name="dock_light">#FAFFFD</color>
    <color name="stroke_light">#DCECE4</color>
    <color name="segment_light">#E5F4ED</color>
    <color name="ring_track_light">#E2EFE9</color>
    <color name="ink_900">#0F172A</color>
    <color name="ink_600">#475569</color>
    <color name="ink_500">#64748B</color>

    <!-- Dark Obsidian-Emerald Theme Surfaces -->
    <color name="bg_dark">#08120E</color>
    <color name="surface_dark">#0F1F18</color>
    <color name="surface_alt_dark">#162D23</color>
    <color name="surface_elevated_dark">#152A21</color>
    <color name="dock_dark">#0D1D16</color>
    <color name="stroke_dark">#1F3B2E</color>
    <color name="segment_dark">#12241C</color>
    <color name="ring_track_dark">#1E382C</color>
    <color name="header_dark">#033B2C</color>
    <color name="tint_emerald_dark">#0D3B2B</color>
    <color name="tint_cream_dark">#2B210C</color>
    <color name="stroke_cream_dark">#785012</color>
    <color name="tint_blue_dark">#0E2438</color>
    <color name="tint_rose_dark">#30121C</color>
    <color name="quiz_right_dark">#0A3626</color>
    <color name="quiz_wrong_dark">#38131A</color>
    <color name="ink_dark_primary">#F1F5F9</color>
    <color name="ink_dark_secondary">#CBD5E1</color>
    <color name="ink_dark_muted">#94A3B8</color>

    <!-- Common -->
    <color name="white">#FFFFFF</color>
    <color name="gold_light">#FCD34D</color>
    <color name="sky_light">#7DD3FC</color>
    <color name="rose_light">#FDA4AF</color>
    <color name="viewer_bar">#F2091E16</color>
</resources>''')

    _w(f"{res}/values/styles.xml", '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="AppTheme" parent="android:Theme.DeviceDefault.Light.NoActionBar">
        <item name="android:colorPrimary">@color/emerald_600</item>
        <item name="android:colorPrimaryDark">@color/emerald_800</item>
        <item name="android:colorAccent">@color/emerald_500</item>
        <item name="android:statusBarColor">@color/emerald_700</item>
        <item name="android:navigationBarColor">@color/surface_light</item>
        <item name="android:windowBackground">@color/bg_light</item>
        <item name="android:textColorHint">@color/ink_500</item>

        <item name="thakerBg">@color/bg_light</item>
        <item name="thakerSurface">@color/surface_light</item>
        <item name="thakerSurfaceAlt">@color/surface_alt_light</item>
        <item name="thakerSurfaceElevated">@color/surface_light</item>
        <item name="thakerPrimary">@color/emerald_600</item>
        <item name="thakerPrimaryDark">@color/emerald_700</item>
        <item name="thakerPrimaryLight">@color/emerald_500</item>
        <item name="thakerPrimaryTint">@color/emerald_100</item>
        <item name="thakerPrimaryBorder">@color/emerald_300</item>
        <item name="thakerTextPrimary">@color/ink_900</item>
        <item name="thakerTextSecondary">@color/ink_600</item>
        <item name="thakerTextMuted">@color/ink_500</item>
        <item name="thakerStroke">@color/stroke_light</item>
        <item name="thakerHeaderBg">@color/emerald_600</item>
        <item name="thakerDockBg">@color/dock_light</item>
        <item name="thakerCreamTint">@color/gold_50</item>
        <item name="thakerCreamStroke">@color/gold_200</item>
        <item name="thakerGoldText">@color/gold_700</item>
        <item name="thakerBlueTint">@color/sky_50</item>
        <item name="thakerBlueText">@color/sky_700</item>
        <item name="thakerRoseTint">@color/rose_50</item>
        <item name="thakerRoseText">@color/rose_700</item>
        <item name="thakerMintTint">@color/emerald_50</item>
        <item name="thakerMintText">@color/emerald_700</item>
        <item name="thakerQuizRightBg">@color/emerald_50</item>
        <item name="thakerQuizRightStroke">@color/emerald_500</item>
        <item name="thakerQuizWrongBg">@color/rose_50</item>
        <item name="thakerQuizWrongStroke">@color/rose_500</item>
        <item name="thakerSegmentTrack">@color/segment_light</item>
        <item name="thakerRingTrack">@color/ring_track_light</item>
    </style>

    <style name="AppTheme.Splash" parent="AppTheme">
        <item name="android:statusBarColor">@color/emerald_950</item>
        <item name="android:navigationBarColor">@color/emerald_950</item>
        <item name="android:windowBackground">@color/emerald_950</item>
    </style>

    <style name="AppTheme.Dark" parent="android:Theme.DeviceDefault.NoActionBar">
        <item name="android:colorPrimary">@color/emerald_500</item>
        <item name="android:colorPrimaryDark">@color/header_dark</item>
        <item name="android:colorAccent">@color/emerald_400</item>
        <item name="android:statusBarColor">@color/header_dark</item>
        <item name="android:navigationBarColor">@color/bg_dark</item>
        <item name="android:windowBackground">@color/bg_dark</item>
        <item name="android:textColorHint">@color/ink_dark_muted</item>

        <item name="thakerBg">@color/bg_dark</item>
        <item name="thakerSurface">@color/surface_dark</item>
        <item name="thakerSurfaceAlt">@color/surface_alt_dark</item>
        <item name="thakerSurfaceElevated">@color/surface_elevated_dark</item>
        <item name="thakerPrimary">@color/emerald_500</item>
        <item name="thakerPrimaryDark">@color/emerald_600</item>
        <item name="thakerPrimaryLight">@color/emerald_400</item>
        <item name="thakerPrimaryTint">@color/tint_emerald_dark</item>
        <item name="thakerPrimaryBorder">@color/emerald_500</item>
        <item name="thakerTextPrimary">@color/ink_dark_primary</item>
        <item name="thakerTextSecondary">@color/ink_dark_secondary</item>
        <item name="thakerTextMuted">@color/ink_dark_muted</item>
        <item name="thakerStroke">@color/stroke_dark</item>
        <item name="thakerHeaderBg">@color/header_dark</item>
        <item name="thakerDockBg">@color/dock_dark</item>
        <item name="thakerCreamTint">@color/tint_cream_dark</item>
        <item name="thakerCreamStroke">@color/stroke_cream_dark</item>
        <item name="thakerGoldText">@color/gold_light</item>
        <item name="thakerBlueTint">@color/tint_blue_dark</item>
        <item name="thakerBlueText">@color/sky_light</item>
        <item name="thakerRoseTint">@color/tint_rose_dark</item>
        <item name="thakerRoseText">@color/rose_light</item>
        <item name="thakerMintTint">@color/tint_emerald_dark</item>
        <item name="thakerMintText">@color/emerald_300</item>
        <item name="thakerQuizRightBg">@color/quiz_right_dark</item>
        <item name="thakerQuizRightStroke">@color/emerald_400</item>
        <item name="thakerQuizWrongBg">@color/quiz_wrong_dark</item>
        <item name="thakerQuizWrongStroke">@color/rose_light</item>
        <item name="thakerSegmentTrack">@color/segment_dark</item>
        <item name="thakerRingTrack">@color/ring_track_dark</item>
    </style>
</resources>''')

    # =========================================================================
    # 2. VECTOR ICONS (Pure Android API 24+ Geometric Material Paths)
    # =========================================================================
    def _vec(name, path_data, size="24dp", viewport="24", color="#FFFFFFFF"):
        _w(f"{res}/drawable/{name}.xml", f'''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="{size}"
    android:height="{size}"
    android:viewportWidth="{viewport}"
    android:viewportHeight="{viewport}">
    <path
        android:fillColor="{color}"
        android:pathData="{path_data}" />
</vector>''')

    _vec("ic_nav_home", "M10,20v-6h4v6h5v-8h3L12,3 2,12h3v8z")
    _vec("ic_nav_subjects", "M4,8h4V4H4v4zM10,20h4v-4h-4v4zM4,20h4v-4H4v4zM4,14h4v-4H4v4zM10,14h4v-4h-4v4zM16,4v4h4V4h-4zM10,8h4V4h-4v4zM16,14h4v-4h-4v4zM16,20h4v-4h-4v4z")
    _vec("ic_nav_library", "M18,2H6c-1.1,0 -2,0.9 -2,2v16c0,1.1 0.9,2 2,2h12c1.1,0 2,-0.9 2,-2V4c0,-1.1 -0.9,-2 -2,-2zM6,4h5v8l-2.5,-1.5L6,12V4z")
    _vec("ic_nav_bookmarks", "M17,3H7c-1.1,0 -2,0.9 -2,2v16l7,-3 7,3V5c0,-1.1 -0.9,-2 -2,-2z")
    _vec("ic_nav_settings", "M19.14,12.94c0.04,-0.3 0.06,-0.61 0.06,-0.94c0,-0.32 -0.02,-0.64 -0.07,-0.94l2.03,-1.58c0.18,-0.14 0.23,-0.41 0.12,-0.61l-1.92,-3.32c-0.12,-0.22 -0.37,-0.29 -0.59,-0.22l-2.39,0.96c-0.5,-0.38 -1.03,-0.7 -1.62,-0.94L14.4,2.81c-0.04,-0.24 -0.24,-0.41 -0.48,-0.41h-3.84c-0.24,0 -0.43,0.17 -0.47,0.41L9.25,5.35C8.66,5.59 8.12,5.92 7.63,6.29L5.24,5.33c-0.22,-0.08 -0.47,0 -0.59,0.22L2.74,8.87C2.62,9.08 2.66,9.34 2.86,9.48l2.03,1.58C4.84,11.36 4.8,11.69 4.8,12s0.02,0.64 0.07,0.94l-2.03,1.58c-0.18,0.14 -0.23,0.41 -0.12,0.61l1.92,3.32c0.12,0.22 0.37,0.29 0.59,0.22l2.39,-0.96c0.5,0.38 1.03,0.7 1.62,0.94l0.36,2.54c0.05,0.24 0.24,0.41 0.48,0.41h3.84c0.24,0 0.44,-0.17 0.47,-0.41l0.36,-2.54c0.59,-0.24 1.13,-0.56 1.62,-0.94l2.39,0.96c0.22,0.08 0.47,0 0.59,-0.22l1.92,-3.32c0.12,-0.22 0.07,-0.47 -0.12,-0.61L19.14,12.94zM12,15.6c-1.98,0 -3.6,-1.62 -3.6,-3.6s1.62,-3.6 3.6,-3.6s3.6,1.62 3.6,3.6S13.98,15.6 12,15.6z")

    _vec("ic_bell", "M12,22c1.1,0 2,-0.9 2,-2h-4c0,1.1 0.89,2 2,2zM18,16v-5c0,-3.07 -1.64,-5.64 -4.5,-6.32V4c0,-0.83 -0.67,-1.5 -1.5,-1.5s-1.5,0.67 -1.5,1.5v0.68C7.63,5.36 6,7.92 6,11v5l-2,2v1h16v-1l-2,-2z")
    _vec("ic_search", "M15.5,14h-0.79l-0.28,-0.27C15.41,12.59 16,11.11 16,9.5 16,5.91 13.09,3 9.5,3S3,5.91 3,9.5 5.91,16 9.5,16c1.61,0 3.09,-0.59 4.23,-1.57l0.27,0.28v0.79l5,4.99L20.49,19l-4.99,-5zM9.5,14C7.01,14 5,11.99 5,9.5S7.01,5 9.5,5 14,7.01 14,9.5 11.99,14 9.5,14z")
    _vec("ic_back_rtl", "M8.59,16.59L13.17,12 8.59,7.41 10,6l6,6 -6,6 -1.41,-1.41z")
    _vec("ic_chevron_left", "M15.41,7.41L14,6l-6,6 6,6 1.41,-1.41L10.83,12z")
    _vec("ic_sparkles", "M19,9l1.25,-2.75L23,5l-2.75,-1.25L19,1l-1.25,2.75L15,5l2.75,1.25L19,9zM11.5,9.5L9,4 6.5,9.5 1,12l5.5,2.5L9,20l2.5,-5.5L17,12l-5.5,-2.5zM19,15l-1.25,2.75L15,19l2.75,1.25L19,23l1.25,-2.75L23,19l-2.75,-1.25L19,15z")
    _vec("ic_bookmark_star", "M17,3H7c-1.1,0 -2,0.9 -2,2v16l7,-3 7,3V5c0,-1.1 -0.9,-2 -2,-2zm-2.42,8.14l-1.36,1.19 0.41,1.76 -1.63,-0.98 -1.63,0.98 0.41,-1.76 -1.36,-1.19 1.79,-0.16 0.79,-1.65 0.79,1.65 1.79,0.16z")
    _vec("ic_bookmark_outline", "M17,3H7c-1.1,0 -2,0.9 -2,2v16l7,-3 7,3V5c0,-1.1 -0.9,-2 -2,-2zm0,15l-5,-2.18L7,18V5h10v13z")
    _vec("ic_moon", "M12,3c-4.97,0 -9,4.03 -9,9s4.03,9 9,9 9,-4.03 9,-9c0,-0.46 -0.04,-0.92 -0.1,-1.36 -0.98,1.37 -2.58,2.26 -4.4,2.26 -2.98,0 -5.4,-2.42 -5.4,-5.4 0,-1.81 0.89,-3.42 2.26,-4.4 -0.44,-0.06 -0.9,-0.1 -1.36,-0.1z")
    _vec("ic_sun", "M12,7c-2.76,0 -5,2.24 -5,5s2.24,5 5,5 5,-2.24 5,-5 -2.24,-5 -5,-5zM2,13h2c0.55,0 1,-0.45 1,-1s-0.45,-1 -1,-1H2c-0.55,0 -1,0.45 -1,1s0.45,1 1,1zm18,0h2c0.55,0 1,-0.45 1,-1s-0.45,-1 -1,-1h-2c-0.55,0 -1,0.45 -1,1s0.45,1 1,1zM11,2v2c0,0.55 0.45,1 1,1s1,-0.45 1,-1V2c0,-0.55 -0.45,-1 -1,-1s-1,0.45 -1,1zm0,18v2c0,0.55 0.45,1 1,1s1,-0.45 1,-1v-2c0,-0.55 -0.45,-1 -1,-1s-1,0.45 -1,1zM5.99,4.58c-0.39,-0.39 -1.03,-0.39 -1.41,0 -0.39,0.39 -0.39,1.03 0,1.41l1.06,1.06c0.39,0.39 1.03,0.39 1.41,0s0.39,-1.03 0,-1.41L5.99,4.58zm12.37,12.37c-0.39,-0.39 -1.03,-0.39 -1.41,0 -0.39,0.39 -0.39,1.03 0,1.41l1.06,1.06c0.39,0.39 1.03,0.39 1.41,0 0.39,-0.39 0.39,-1.03 0,-1.41l-1.06,-1.06zm1.06,-10.96c0.39,-0.39 0.39,-1.03 0,-1.41 -0.39,-0.39 -1.03,-0.39 -1.41,0l-1.06,1.06c-0.39,0.39 -0.39,1.03 0,1.41s1.03,0.39 1.41,0l1.06,-1.06zM7.05,18.36c0.39,-0.39 0.39,-1.03 0,-1.41 -0.39,-0.39 -1.03,-0.39 -1.41,0l-1.06,1.06c-0.39,0.39 -0.39,1.03 0,1.41s1.03,0.39 1.41,0l1.06,-1.06z")
    _vec("ic_flask_3d", "M6,20c-1.1,0 -1.78,-1.17 -1.25,-2.13L9,10.2V5H7V3h10v2h-2v5.2l4.25,7.67c0.53,0.96 -0.16,2.13 -1.25,2.13H6zM13.38,13H10.62l-1.7,3h6.16l-1.7,-3z")
    _vec("ic_trophy", "M19,5h-2V3H7v2H5c-1.1,0 -2,0.9 -2,2v1c0,2.55 1.92,4.63 4.39,4.94 0.63,1.5 1.98,2.63 3.61,2.96V19H7v2h10v-2h-4v-3.1c1.63,-0.33 2.98,-1.46 3.61,-2.96C19.08,12.63 21,10.55 21,8V7c0,-1.1 -0.9,-2 -2,-2zM5,8V7h2v3.82C5.84,10.4 5,9.3 5,8zM19,8c0,1.3 -0.84,2.4 -2,2.82V7h2v1z")
    _vec("ic_mistake_refresh", "M17.65,6.35C16.2,4.9 14.21,4 12,4c-4.42,0 -7.99,3.58 -7.99,8s3.57,8 7.99,8c3.73,0 6.84,-2.55 7.73,-6h-2.08c-0.82,2.33 -3.04,4 -5.65,4 -3.31,0 -6,-2.69 -6,-6s2.69,-6 6,-6c1.66,0 3.14,0.69 4.22,1.78L13,11h7V4l-2.35,2.35z")
    _vec("ic_summary_notes", "M14,2H6c-1.1,0 -1.99,0.9 -1.99,2L4,20c0,1.1 0.89,2 1.99,2H18c1.1,0 2,-0.9 2,-2V8l-6,-6zm2,16H8v-2h8v2zm0,-4H8v-2h8v2zm-3,-5V3.5L18.5,9H13z")
    _vec("ic_flame", "M13.5,0.67s0.74,2.65 0.74,4.8c0,2.06 -1.35,3.73 -3.41,3.73 -2.07,0 -3.63,-1.67 -3.63,-3.73l0.03,-0.36C5.21,7.51 4,10.62 4,14c0,4.42 3.58,8 8,8s8,-3.58 8,-8C20,8.61 17.41,3.8 13.5,0.67zM11.71,19c-1.78,0 -3.22,-1.4 -3.22,-3.14 0,-1.62 1.05,-2.76 2.81,-3.12 1.77,-0.36 3.6,-1.21 4.62,-2.58 0.39,1.29 0.59,2.65 0.59,4.04 0,2.65 -2.15,4.8 -4.8,4.8z")
    _vec("ic_calendar", "M19,4h-1V2h-2v2H8V2H6v2H5c-1.11,0 -1.99,0.9 -1.99,2L3,20c0,1.1 0.89,2 2,2h14c1.1,0 2,-0.9 2,-2V6c0,-1.1 -0.9,-2 -2,-2zm0,16H5V9h14v11z")
    _vec("ic_check", "M9,16.17L4.83,12l-1.42,1.41L9,19 21,7l-1.41,-1.41z")
    _vec("ic_close", "M19,6.41L17.59,5 12,10.59 6.41,5 5,6.41 10.59,12 5,17.59 6.41,19 12,13.41 17.59,19 19,17.59 13.41,12z")
    _vec("ic_trash", "M6,19c0,1.1 0.9,2 2,2h8c1.1,0 2,-0.9 2,-2V7H6v12zM19,4h-3.5l-1,-1h-5l-1,1H5v2h14V4z")
    _vec("ic_book_open", "M21,5c-1.11,-0.35 -2.33,-0.5 -3.5,-0.5 -1.95,0 -4.05,0.4 -5.5,1.5 -1.45,-1.1 -3.55,-1.5 -5.5,-1.5S2.45,4.9 1,6v14.65c0,0.25 0.25,0.5 0.5,0.5 0.1,0 0.15,-0.05 0.25,-0.05C3.1,20.45 5.05,20 6.5,20c1.95,0 4.05,0.4 5.5,1.5 1.35,-0.85 3.8,-1.5 5.5,-1.5 1.65,0 3.35,0.3 4.75,1.05 0.1,0.05 0.15,0.05 0.25,0.05 0.25,0 0.5,-0.25 0.5,-0.5V6c-0.6,-0.45 -1.25,-0.75 -2,-1zm0,13.5c-1.1,-0.35 -2.3,-0.5 -3.5,-0.5 -1.7,0 -4.15,0.65 -5.5,1.5V8c1.35,-0.85 3.8,-1.5 5.5,-1.5 1.2,0 2.4,0.15 3.5,0.5v11.5z")
    _vec("ic_quiz_bolt", "M7,2v11h3v9l7,-12h-4l4,-8z")
    _vec("ic_index_list", "M3,13h2v-2H3v2zm0,4h2v-2H3v2zm0,-8h2V7H3v2zm4,4h14v-2H7v2zm0,4h14v-2H7v2zM7,7v2h14V7H7z")
    _vec("ic_zoom_reset", "M15,3l2.3,2.3 -2.89,2.87 1.42,1.42L18.7,6.7 21,9V3h-6zM3,9l2.3,-2.3 2.87,2.89 1.42,-1.42L6.7,5.3 9,3H3v6zm6,12l-2.3,-2.3 2.89,-2.87 -1.42,-1.42L5.3,17.3 3,15v6h6zm12,-6l-2.3,2.3 -2.87,-2.89 -1.42,1.42 2.89,2.87L15,21h6v-6z")
    _vec("ic_target_goal", "M12,2C6.49,2 2,6.49 2,12s4.49,10 10,10 10,-4.49 10,-10S17.51,2 12,2zm0,18c-4.41,0 -8,-3.59 -8,-8s3.59,-8 8,-8 8,3.59 8,8 -3.59,8 -8,8zm3,-8c0,1.66 -1.34,3 -3,3s-3,-1.34 -3,-3 1.34,-3 3,-3 3,1.34 3,3z")
    _vec("ic_sliders", "M3,17v2h6v-2H3zM3,5v2h10V5H3zm10,16v-2h8v-2h-8v-2h-2v6h2zM7,9v2H3v2h4v2h2V9H7zm14,4v-2H11v2h10zm-6,-4h2V7h4V5h-4V3h-2v6z")

    # =========================================================================
    # 3. SHAPE & GRADIENT DRAWABLES
    # =========================================================================
    _w(f"{res}/drawable/bg_gradient_emerald.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <gradient
        android:angle="135"
        android:startColor="@color/emerald_600"
        android:centerColor="@color/emerald_800"
        android:endColor="@color/emerald_950" />
</shape>''')

    _w(f"{res}/drawable/bg_emerald_header_curved.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <gradient
        android:angle="135"
        android:startColor="@color/emerald_500"
        android:centerColor="@color/emerald_600"
        android:endColor="@color/emerald_800" />
    <corners
        android:bottomLeftRadius="38dp"
        android:bottomRightRadius="38dp" />
</shape>''')

    _w(f"{res}/drawable/card_hero_lab.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <gradient
        android:angle="135"
        android:startColor="@color/emerald_500"
        android:endColor="@color/emerald_700" />
    <stroke android:width="1dp" android:color="@color/emerald_300" />
    <corners android:radius="26dp" />
</shape>''')

    _w(f"{res}/drawable/bg_glass_circle.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#2EFFFFFF" />
    <stroke android:width="1dp" android:color="#52FFFFFF" />
    <corners android:radius="22dp" />
</shape>''')

    _w(f"{res}/drawable/btn_glass_pill.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#26FFFFFF" />
    <stroke android:width="1dp" android:color="#4DFFFFFF" />
    <corners android:radius="20dp" />
</shape>''')

    _w(f"{res}/drawable/bottom_dock_pill.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerDockBg" />
    <stroke android:width="1.2dp" android:color="?attr/thakerStroke" />
    <corners android:radius="32dp" />
</shape>''')

    _w(f"{res}/drawable/nav_center_circle.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <gradient
        android:angle="135"
        android:startColor="@color/emerald_400"
        android:endColor="@color/emerald_700" />
    <stroke android:width="3dp" android:color="?attr/thakerDockBg" />
    <corners android:radius="34dp" />
</shape>''')

    _w(f"{res}/drawable/nav_active_pill.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerPrimaryTint" />
    <corners android:radius="14dp" />
</shape>''')

    _w(f"{res}/drawable/card_surface.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerSurface" />
    <stroke android:width="1dp" android:color="?attr/thakerStroke" />
    <corners android:radius="20dp" />
</shape>''')

    _w(f"{res}/drawable/card_surface_lg.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerSurfaceElevated" />
    <stroke android:width="1dp" android:color="?attr/thakerStroke" />
    <corners android:radius="26dp" />
</shape>''')

    _w(f"{res}/drawable/card_featured_emerald.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerSurface" />
    <stroke android:width="1.5dp" android:color="?attr/thakerPrimaryBorder" />
    <corners android:radius="26dp" />
</shape>''')

    _w(f"{res}/drawable/card_emerald_tint.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerMintTint" />
    <stroke android:width="1dp" android:color="?attr/thakerPrimaryBorder" />
    <corners android:radius="20dp" />
</shape>''')

    _w(f"{res}/drawable/card_cream_tint.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerCreamTint" />
    <stroke android:width="1dp" android:color="?attr/thakerCreamStroke" />
    <corners android:radius="20dp" />
</shape>''')

    _w(f"{res}/drawable/bg_segment_container.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerSegmentTrack" />
    <stroke android:width="1dp" android:color="?attr/thakerStroke" />
    <corners android:radius="24dp" />
</shape>''')

    _w(f"{res}/drawable/bg_segment_active.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerPrimary" />
    <corners android:radius="20dp" />
</shape>''')

    _w(f"{res}/drawable/bg_search_box.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerSurface" />
    <stroke android:width="1.2dp" android:color="?attr/thakerStroke" />
    <corners android:radius="24dp" />
</shape>''')

    _w(f"{res}/drawable/btn_primary.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerPrimary" />
    <corners android:radius="18dp" />
</shape>''')

    _w(f"{res}/drawable/btn_outline_emerald.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerSurface" />
    <stroke android:width="1.4dp" android:color="?attr/thakerPrimary" />
    <corners android:radius="18dp" />
</shape>''')

    _w(f"{res}/drawable/btn_gold.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="@color/gold_500" />
    <corners android:radius="18dp" />
</shape>''')

    _w(f"{res}/drawable/pill_mint.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerMintTint" />
    <corners android:radius="16dp" />
</shape>''')

    _w(f"{res}/drawable/pill_gold.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerCreamTint" />
    <corners android:radius="16dp" />
</shape>''')

    _w(f"{res}/drawable/pill_rose.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerRoseTint" />
    <corners android:radius="16dp" />
</shape>''')

    _w(f"{res}/drawable/pill_blue_soft.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerBlueTint" />
    <corners android:radius="16dp" />
</shape>''')

    _w(f"{res}/drawable/pill_gray.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerSurfaceAlt" />
    <corners android:radius="16dp" />
</shape>''')

    _w(f"{res}/drawable/quiz_opt_idle.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerSurface" />
    <stroke android:width="1.3dp" android:color="?attr/thakerStroke" />
    <corners android:radius="18dp" />
</shape>''')

    _w(f"{res}/drawable/quiz_opt_right.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerQuizRightBg" />
    <stroke android:width="2dp" android:color="?attr/thakerQuizRightStroke" />
    <corners android:radius="18dp" />
</shape>''')

    _w(f"{res}/drawable/quiz_opt_wrong.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerQuizWrongBg" />
    <stroke android:width="2dp" android:color="?attr/thakerQuizWrongStroke" />
    <corners android:radius="18dp" />
</shape>''')

    _w(f"{res}/drawable/toolbar_floating.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="@color/viewer_bar" />
    <corners android:radius="22dp" />
</shape>''')

    _w(f"{res}/drawable/bg_toolbar_btn.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#2EFFFFFF" />
    <corners android:radius="14dp" />
</shape>''')

    _w(f"{res}/drawable/progress_mini_emerald.xml", '''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@android:id/background">
        <shape>
            <corners android:radius="8dp" />
            <solid android:color="?attr/thakerRingTrack" />
        </shape>
    </item>
    <item android:id="@android:id/progress">
        <clip>
            <shape>
                <corners android:radius="8dp" />
                <gradient
                    android:angle="0"
                    android:startColor="@color/emerald_400"
                    android:endColor="@color/emerald_600" />
            </shape>
        </clip>
    </item>
</layer-list>''')

    _w(f"{res}/drawable/circle_dot_active.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="?attr/thakerPrimary" />
    <corners android:radius="4dp" />
</shape>''')

    # =========================================================================
    # 4. LAYOUTS
    # =========================================================================

    # 4.1 Floating Dock Navigation Bar (5 Tabs + Raised Glowing Home Circle)
    _w(f"{res}/layout/layout_bottom_dock.xml", '''<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/bottom_dock_root"
    android:layout_width="match_parent"
    android:layout_height="90dp"
    android:clipChildren="false"
    android:clipToPadding="false"
    android:paddingStart="12dp"
    android:paddingEnd="12dp"
    android:paddingBottom="10dp">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="64dp"
        android:layout_gravity="bottom"
        android:background="@drawable/bottom_dock_pill"
        android:elevation="12dp"
        android:gravity="center_vertical"
        android:orientation="horizontal"
        android:paddingStart="6dp"
        android:paddingEnd="6dp">

        <!-- 1. Settings -->
        <LinearLayout
            android:id="@+id/nav_settings"
            android:layout_width="0dp"
            android:layout_height="52dp"
            android:layout_weight="1"
            android:clickable="true"
            android:focusable="true"
            android:gravity="center"
            android:orientation="vertical"
            android:padding="4dp">

            <ImageView
                android:id="@+id/nav_settings_icon"
                android:layout_width="22dp"
                android:layout_height="22dp"
                android:src="@drawable/ic_nav_settings"
                android:tint="?attr/thakerTextMuted" />

            <TextView
                android:id="@+id/nav_settings_lbl"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="2dp"
                android:text="الإعدادات"
                android:textColor="?attr/thakerTextMuted"
                android:textSize="10sp"
                android:textStyle="bold" />

            <View
                android:id="@+id/nav_settings_dot"
                android:layout_width="14dp"
                android:layout_height="3dp"
                android:layout_marginTop="2dp"
                android:background="@drawable/circle_dot_active"
                android:visibility="invisible" />
        </LinearLayout>

        <!-- 2. Bookmarks -->
        <LinearLayout
            android:id="@+id/nav_bookmarks"
            android:layout_width="0dp"
            android:layout_height="52dp"
            android:layout_weight="1"
            android:clickable="true"
            android:focusable="true"
            android:gravity="center"
            android:orientation="vertical"
            android:padding="4dp">

            <ImageView
                android:id="@+id/nav_bookmarks_icon"
                android:layout_width="22dp"
                android:layout_height="22dp"
                android:src="@drawable/ic_nav_bookmarks"
                android:tint="?attr/thakerTextMuted" />

            <TextView
                android:id="@+id/nav_bookmarks_lbl"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="2dp"
                android:text="المحفوظات"
                android:textColor="?attr/thakerTextMuted"
                android:textSize="10sp"
                android:textStyle="bold" />

            <View
                android:id="@+id/nav_bookmarks_dot"
                android:layout_width="14dp"
                android:layout_height="3dp"
                android:layout_marginTop="2dp"
                android:background="@drawable/circle_dot_active"
                android:visibility="invisible" />
        </LinearLayout>

        <!-- 3. Center Spacer for Raised Home Circle -->
        <View
            android:layout_width="72dp"
            android:layout_height="match_parent" />

        <!-- 4. Library -->
        <LinearLayout
            android:id="@+id/nav_library"
            android:layout_width="0dp"
            android:layout_height="52dp"
            android:layout_weight="1"
            android:clickable="true"
            android:focusable="true"
            android:gravity="center"
            android:orientation="vertical"
            android:padding="4dp">

            <ImageView
                android:id="@+id/nav_library_icon"
                android:layout_width="22dp"
                android:layout_height="22dp"
                android:src="@drawable/ic_nav_library"
                android:tint="?attr/thakerTextMuted" />

            <TextView
                android:id="@+id/nav_library_lbl"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="2dp"
                android:text="المكتبة"
                android:textColor="?attr/thakerTextMuted"
                android:textSize="10sp"
                android:textStyle="bold" />

            <View
                android:id="@+id/nav_library_dot"
                android:layout_width="14dp"
                android:layout_height="3dp"
                android:layout_marginTop="2dp"
                android:background="@drawable/circle_dot_active"
                android:visibility="invisible" />
        </LinearLayout>

        <!-- 5. Subjects -->
        <LinearLayout
            android:id="@+id/nav_subjects"
            android:layout_width="0dp"
            android:layout_height="52dp"
            android:layout_weight="1"
            android:clickable="true"
            android:focusable="true"
            android:gravity="center"
            android:orientation="vertical"
            android:padding="4dp">

            <ImageView
                android:id="@+id/nav_subjects_icon"
                android:layout_width="22dp"
                android:layout_height="22dp"
                android:src="@drawable/ic_nav_subjects"
                android:tint="?attr/thakerTextMuted" />

            <TextView
                android:id="@+id/nav_subjects_lbl"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="2dp"
                android:text="المواد"
                android:textColor="?attr/thakerTextMuted"
                android:textSize="10sp"
                android:textStyle="bold" />

            <View
                android:id="@+id/nav_subjects_dot"
                android:layout_width="14dp"
                android:layout_height="3dp"
                android:layout_marginTop="2dp"
                android:background="@drawable/circle_dot_active"
                android:visibility="invisible" />
        </LinearLayout>
    </LinearLayout>

    <!-- Raised Floating Center Home Button -->
    <LinearLayout
        android:id="@+id/nav_home"
        android:layout_width="64dp"
        android:layout_height="64dp"
        android:layout_gravity="top|center_horizontal"
        android:background="@drawable/nav_center_circle"
        android:clickable="true"
        android:elevation="18dp"
        android:focusable="true"
        android:gravity="center"
        android:orientation="vertical">

        <ImageView
            android:id="@+id/nav_home_icon"
            android:layout_width="26dp"
            android:layout_height="26dp"
            android:src="@drawable/ic_nav_home"
            android:tint="@color/white" />

        <TextView
            android:id="@+id/nav_home_lbl"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="الرئيسية"
            android:textColor="@color/white"
            android:textSize="9sp"
            android:textStyle="bold" />
    </LinearLayout>
</FrameLayout>''')

    # 4.2 Splash Screen
    _w(f"{res}/layout/activity_splash.xml", '''<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/splash_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/bg_gradient_emerald"
    android:layoutDirection="rtl">

    <ImageView
        android:id="@+id/splash_rays_img"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:alpha="0.88"
        android:scaleType="centerCrop"
        android:src="@drawable/splash_rays" />

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_gravity="center"
        android:gravity="center"
        android:orientation="vertical"
        android:padding="28dp">

        <ImageView
            android:id="@+id/splash_logo_card"
            android:layout_width="136dp"
            android:layout_height="136dp"
            android:elevation="14dp"
            android:src="@drawable/logo_splash_card" />

        <TextView
            android:id="@+id/splash_title"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:letterSpacing="0.02"
            android:text="ذاكر"
            android:textColor="@color/white"
            android:textSize="44sp"
            android:textStyle="bold" />

        <TextView
            android:id="@+id/splash_subtitle"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:gravity="center"
            android:text="رفيقك التفاعلي للتفوق في الثانوية والإعدادية"
            android:textColor="@color/emerald_100"
            android:textSize="15sp" />

        <LinearLayout
            android:id="@+id/splash_badge"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="18dp"
            android:background="@drawable/btn_glass_pill"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingStart="16dp"
            android:paddingTop="8dp"
            android:paddingEnd="16dp"
            android:paddingBottom="8dp">

            <ImageView
                android:layout_width="16dp"
                android:layout_height="16dp"
                android:layout_marginEnd="8dp"
                android:src="@drawable/ic_sparkles"
                android:tint="@color/gold_light" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="14 كتاباً تفاعلياً • مختبرات 3D • اختبارات ذكية"
                android:textColor="@color/white"
                android:textSize="12sp"
                android:textStyle="bold" />
        </LinearLayout>

        <ProgressBar
            android:id="@+id/splash_loader_bar"
            style="?android:attr/progressBarStyleHorizontal"
            android:layout_width="140dp"
            android:layout_height="4dp"
            android:layout_marginTop="28dp"
            android:indeterminate="true" />
    </LinearLayout>

    <TextView
        android:id="@+id/splash_footer"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="bottom|center_horizontal"
        android:layout_marginBottom="32dp"
        android:text="منهج اليمن التعليمي • يعمل 100% بدون إنترنت"
        android:textColor="@color/emerald_200"
        android:textSize="12sp" />
</FrameLayout>''')

    # 4.3 Onboarding Activity
    _w(f"{res}/layout/activity_onboarding.xml", '''<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/onb_scroll"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="?attr/thakerBg"
    android:fillViewport="true"
    android:layoutDirection="rtl">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:paddingBottom="32dp">

        <!-- Curved Emerald Hero Welcome -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@drawable/bg_emerald_header_curved"
            android:gravity="center"
            android:orientation="vertical"
            android:paddingStart="24dp"
            android:paddingTop="38dp"
            android:paddingEnd="24dp"
            android:paddingBottom="28dp">

            <ImageView
                android:layout_width="86dp"
                android:layout_height="86dp"
                android:src="@drawable/logo_splash_card" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="14dp"
                android:text="مرحباً بك في ذاكر!"
                android:textColor="@color/white"
                android:textSize="26sp"
                android:textStyle="bold" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp"
                android:gravity="center"
                android:text="خصّص مسارك الدراسي في ثوانٍ لتصل إلى أعلى الدرجات"
                android:textColor="@color/emerald_100"
                android:textSize="14sp" />
        </LinearLayout>

        <!-- Student Name Card -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginStart="20dp"
            android:layout_marginTop="-18dp"
            android:layout_marginEnd="20dp"
            android:background="@drawable/card_surface_lg"
            android:elevation="6dp"
            android:orientation="vertical"
            android:padding="20dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="1. ما اسمك يا بطل؟"
                android:textColor="?attr/thakerTextPrimary"
                android:textSize="16sp"
                android:textStyle="bold" />

            <EditText
                android:id="@+id/et_name"
                android:layout_width="match_parent"
                android:layout_height="52dp"
                android:layout_marginTop="10dp"
                android:background="@drawable/bg_search_box"
                android:gravity="center_vertical|start"
                android:hint="اكتب اسمك الأول هنا..."
                android:inputType="textPersonName"
                android:paddingStart="16dp"
                android:paddingEnd="16dp"
                android:textColor="?attr/thakerTextPrimary"
                android:textSize="15sp" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="20dp"
                android:text="2. اختر مرحلتك الدراسية"
                android:textColor="?attr/thakerTextPrimary"
                android:textSize="16sp"
                android:textStyle="bold" />

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="12dp"
                android:orientation="horizontal">

                <LinearLayout
                    android:id="@+id/btn_stage_sec"
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_marginEnd="8dp"
                    android:layout_weight="1"
                    android:background="@drawable/card_featured_emerald"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center"
                    android:orientation="vertical"
                    android:padding="14dp">

                    <ImageView
                        android:layout_width="52dp"
                        android:layout_height="52dp"
                        android:src="@drawable/ic_stage_sec" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="8dp"
                        android:text="الثالث الثانوي"
                        android:textColor="?attr/thakerTextPrimary"
                        android:textSize="14sp"
                        android:textStyle="bold" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="12 مادة ومختبرات"
                        android:textColor="?attr/thakerPrimary"
                        android:textSize="11sp" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/btn_stage_prep"
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="8dp"
                    android:layout_weight="1"
                    android:background="@drawable/card_surface"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center"
                    android:orientation="vertical"
                    android:padding="14dp">

                    <ImageView
                        android:layout_width="52dp"
                        android:layout_height="52dp"
                        android:src="@drawable/ic_stage_prep" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="8dp"
                        android:text="الصف التاسع"
                        android:textColor="?attr/thakerTextPrimary"
                        android:textSize="14sp"
                        android:textStyle="bold" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="العلوم والرياضيات"
                        android:textColor="?attr/thakerTextSecondary"
                        android:textSize="11sp" />
                </LinearLayout>
            </LinearLayout>

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="20dp"
                android:text="3. كم يوماً متبقياً للامتحان الوزاري؟"
                android:textColor="?attr/thakerTextPrimary"
                android:textSize="16sp"
                android:textStyle="bold" />

            <!-- Quick Duration Chips -->
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:orientation="horizontal">

                <TextView
                    android:id="@+id/chip_days_15"
                    android:layout_width="0dp"
                    android:layout_height="38dp"
                    android:layout_marginEnd="6dp"
                    android:layout_weight="1"
                    android:background="@drawable/pill_gray"
                    android:gravity="center"
                    android:text="15 يوماً"
                    android:textColor="?attr/thakerTextPrimary"
                    android:textSize="12sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/chip_days_30"
                    android:layout_width="0dp"
                    android:layout_height="38dp"
                    android:layout_marginEnd="6dp"
                    android:layout_weight="1"
                    android:background="@drawable/pill_mint"
                    android:gravity="center"
                    android:text="30 يوماً"
                    android:textColor="?attr/thakerPrimary"
                    android:textSize="12sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/chip_days_60"
                    android:layout_width="0dp"
                    android:layout_height="38dp"
                    android:layout_marginEnd="6dp"
                    android:layout_weight="1"
                    android:background="@drawable/pill_gray"
                    android:gravity="center"
                    android:text="60 يوماً"
                    android:textColor="?attr/thakerTextPrimary"
                    android:textSize="12sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/chip_days_90"
                    android:layout_width="0dp"
                    android:layout_height="38dp"
                    android:layout_weight="1"
                    android:background="@drawable/pill_gray"
                    android:gravity="center"
                    android:text="90 يوماً"
                    android:textColor="?attr/thakerTextPrimary"
                    android:textSize="12sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <EditText
                android:id="@+id/et_days"
                android:layout_width="match_parent"
                android:layout_height="48dp"
                android:layout_marginTop="10dp"
                android:background="@drawable/bg_search_box"
                android:gravity="center_vertical|start"
                android:hint="أو أدخل عدداً مخصصاً (مثلاً: 45)"
                android:inputType="number"
                android:paddingStart="16dp"
                android:paddingEnd="16dp"
                android:text="45"
                android:textColor="?attr/thakerTextPrimary"
                android:textSize="14sp" />

            <Button
                android:id="@+id/btn_finish_onboarding"
                android:layout_width="match_parent"
                android:layout_height="54dp"
                android:layout_marginTop="24dp"
                android:background="@drawable/btn_primary"
                android:elevation="4dp"
                android:text="ابدأ رحلة التفوق الآن"
                android:textColor="@color/white"
                android:textSize="16sp"
                android:textStyle="bold" />
        </LinearLayout>
    </LinearLayout>
</ScrollView>''')

    # 4.4 MainActivity Multi-Tab Showcase Layout
    _w(f"{res}/layout/activity_main.xml", '''<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/main_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="?attr/thakerBg"
    android:layoutDirection="rtl">

    <!-- ===================== TAB 1: HOME ===================== -->
    <ScrollView
        android:id="@+id/view_home"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:clipToPadding="false"
        android:paddingBottom="102dp"
        android:scrollbars="none">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical">

            <!-- Sculpted Emerald Wave Header -->
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:background="@drawable/bg_emerald_header_curved"
                android:orientation="vertical"
                android:paddingStart="18dp"
                android:paddingTop="18dp"
                android:paddingEnd="18dp"
                android:paddingBottom="52dp">

                <!-- Top Floating Action Bar -->
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:gravity="center_vertical"
                    android:orientation="horizontal">

                    <ImageView
                        android:layout_width="42dp"
                        android:layout_height="42dp"
                        android:src="@drawable/avatar_student" />

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_marginStart="10dp"
                        android:layout_weight="1"
                        android:orientation="vertical">

                        <TextView
                            android:id="@+id/tv_greeting"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="أهلاً بك يا بطل!"
                            android:textColor="@color/white"
                            android:textSize="18sp"
                            android:textStyle="bold" />

                        <TextView
                            android:id="@+id/tv_stage_badge"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="الثالث الثانوي • طريق التميز"
                            android:textColor="@color/emerald_100"
                            android:textSize="12sp" />
                    </LinearLayout>

                    <FrameLayout
                        android:id="@+id/btn_top_search"
                        android:layout_width="40dp"
                        android:layout_height="40dp"
                        android:layout_marginEnd="8dp"
                        android:background="@drawable/bg_glass_circle"
                        android:clickable="true"
                        android:focusable="true">

                        <ImageView
                            android:layout_width="20dp"
                            android:layout_height="20dp"
                            android:layout_gravity="center"
                            android:src="@drawable/ic_search"
                            android:tint="@color/white" />
                    </FrameLayout>

                    <FrameLayout
                        android:id="@+id/btn_top_progress"
                        android:layout_width="40dp"
                        android:layout_height="40dp"
                        android:layout_marginEnd="8dp"
                        android:background="@drawable/bg_glass_circle"
                        android:clickable="true"
                        android:focusable="true">

                        <ImageView
                            android:layout_width="20dp"
                            android:layout_height="20dp"
                            android:layout_gravity="center"
                            android:src="@drawable/ic_bell"
                            android:tint="@color/white" />
                    </FrameLayout>

                    <FrameLayout
                        android:id="@+id/btn_top_dark"
                        android:layout_width="40dp"
                        android:layout_height="40dp"
                        android:background="@drawable/bg_glass_circle"
                        android:clickable="true"
                        android:focusable="true">

                        <ImageView
                            android:id="@+id/iv_top_dark_icon"
                            android:layout_width="20dp"
                            android:layout_height="20dp"
                            android:layout_gravity="center"
                            android:src="@drawable/ic_moon"
                            android:tint="@color/white" />
                    </FrameLayout>
                </LinearLayout>

                <!-- Countdown + Streak Row inside Header -->
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="16dp"
                    android:orientation="horizontal">

                    <LinearLayout
                        android:id="@+id/btn_countdown_pill"
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_marginEnd="8dp"
                        android:layout_weight="1.35"
                        android:background="@drawable/btn_glass_pill"
                        android:clickable="true"
                        android:focusable="true"
                        android:gravity="center_vertical"
                        android:orientation="horizontal"
                        android:paddingStart="12dp"
                        android:paddingTop="8dp"
                        android:paddingEnd="12dp"
                        android:paddingBottom="8dp">

                        <ImageView
                            android:layout_width="17dp"
                            android:layout_height="17dp"
                            android:layout_marginEnd="8dp"
                            android:src="@drawable/ic_calendar"
                            android:tint="@color/gold_light" />

                        <TextView
                            android:id="@+id/tv_countdown"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="متبقي 45 يوماً للامتحان"
                            android:textColor="@color/white"
                            android:textSize="12sp"
                            android:textStyle="bold" />
                    </LinearLayout>

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:background="@drawable/btn_glass_pill"
                        android:gravity="center_vertical"
                        android:orientation="horizontal"
                        android:paddingStart="12dp"
                        android:paddingTop="8dp"
                        android:paddingEnd="12dp"
                        android:paddingBottom="8dp">

                        <ImageView
                            android:layout_width="17dp"
                            android:layout_height="17dp"
                            android:layout_marginEnd="6dp"
                            android:src="@drawable/ic_flame"
                            android:tint="@color/gold_light" />

                        <TextView
                            android:id="@+id/tv_home_streak"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="نشاطك: 1 يوم"
                            android:textColor="@color/white"
                            android:textSize="12sp"
                            android:textStyle="bold" />
                    </LinearLayout>
                </LinearLayout>
            </LinearLayout>

            <!-- Hero Spotlight: Interactive 3D Labs Banner (overlapping wave header) -->
            <LinearLayout
                android:id="@+id/card_labs_spotlight"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginStart="16dp"
                android:layout_marginTop="-36dp"
                android:layout_marginEnd="16dp"
                android:background="@drawable/card_hero_lab"
                android:elevation="10dp"
                android:gravity="center_vertical"
                android:orientation="horizontal"
                android:padding="16dp">

                <LinearLayout
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_weight="1"
                    android:orientation="vertical">

                    <LinearLayout
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:background="@drawable/btn_glass_pill"
                        android:gravity="center_vertical"
                        android:orientation="horizontal"
                        android:paddingStart="10dp"
                        android:paddingTop="4dp"
                        android:paddingEnd="10dp"
                        android:paddingBottom="4dp">

                        <ImageView
                            android:layout_width="13dp"
                            android:layout_height="13dp"
                            android:layout_marginEnd="5dp"
                            android:src="@drawable/ic_sparkles"
                            android:tint="@color/gold_light" />

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="مختبرات ثلاثية الأبعاد"
                            android:textColor="@color/white"
                            android:textSize="11sp"
                            android:textStyle="bold" />
                    </LinearLayout>

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="8dp"
                        android:text="جرّب التجارب العلمية بتفاعل حيّ!"
                        android:textColor="@color/white"
                        android:textSize="16sp"
                        android:textStyle="bold" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="3dp"
                        android:text="كيمياء، فيزياء، أحياء وهندسة تحليلية"
                        android:textColor="@color/emerald_100"
                        android:textSize="12sp" />

                    <!-- 4 Quick 3D Lab Pills -->
                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="10dp"
                        android:orientation="horizontal">

                        <TextView
                            android:id="@+id/pill_lab_chem"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginEnd="5dp"
                            android:background="@drawable/btn_glass_pill"
                            android:clickable="true"
                            android:focusable="true"
                            android:paddingStart="9dp"
                            android:paddingTop="5dp"
                            android:paddingEnd="9dp"
                            android:paddingBottom="5dp"
                            android:text="كيمياء"
                            android:textColor="@color/white"
                            android:textSize="11sp"
                            android:textStyle="bold" />

                        <TextView
                            android:id="@+id/pill_lab_phys"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginEnd="5dp"
                            android:background="@drawable/btn_glass_pill"
                            android:clickable="true"
                            android:focusable="true"
                            android:paddingStart="9dp"
                            android:paddingTop="5dp"
                            android:paddingEnd="9dp"
                            android:paddingBottom="5dp"
                            android:text="فيزياء"
                            android:textColor="@color/white"
                            android:textSize="11sp"
                            android:textStyle="bold" />

                        <TextView
                            android:id="@+id/pill_lab_bio"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginEnd="5dp"
                            android:background="@drawable/btn_glass_pill"
                            android:clickable="true"
                            android:focusable="true"
                            android:paddingStart="9dp"
                            android:paddingTop="5dp"
                            android:paddingEnd="9dp"
                            android:paddingBottom="5dp"
                            android:text="أحياء"
                            android:textColor="@color/white"
                            android:textSize="11sp"
                            android:textStyle="bold" />

                        <TextView
                            android:id="@+id/pill_lab_math"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:background="@drawable/btn_glass_pill"
                            android:clickable="true"
                            android:focusable="true"
                            android:paddingStart="9dp"
                            android:paddingTop="5dp"
                            android:paddingEnd="9dp"
                            android:paddingBottom="5dp"
                            android:text="رياضيات"
                            android:textColor="@color/white"
                            android:textSize="11sp"
                            android:textStyle="bold" />
                    </LinearLayout>
                </LinearLayout>

                <ImageView
                    android:id="@+id/iv_hero_lab"
                    android:layout_width="102dp"
                    android:layout_height="102dp"
                    android:layout_marginStart="8dp"
                    android:src="@drawable/illus_hero_study" />
            </LinearLayout>

            <!-- Instant Stage Segmented Switcher -->
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="48dp"
                android:layout_marginStart="16dp"
                android:layout_marginTop="16dp"
                android:layout_marginEnd="16dp"
                android:background="@drawable/bg_segment_container"
                android:orientation="horizontal"
                android:padding="4dp">

                <TextView
                    android:id="@+id/btn_home_seg_sec"
                    android:layout_width="0dp"
                    android:layout_height="match_parent"
                    android:layout_weight="1"
                    android:background="@drawable/bg_segment_active"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center"
                    android:text="الثانوية (الصف 12)"
                    android:textColor="@color/white"
                    android:textSize="13sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/btn_home_seg_prep"
                    android:layout_width="0dp"
                    android:layout_height="match_parent"
                    android:layout_weight="1"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center"
                    android:text="الإعدادية (الصف 9)"
                    android:textColor="?attr/thakerTextSecondary"
                    android:textSize="13sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <!-- Featured Resume Study Card -->
            <LinearLayout
                android:id="@+id/card_resume_study"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginStart="16dp"
                android:layout_marginTop="14dp"
                android:layout_marginEnd="16dp"
                android:background="@drawable/card_featured_emerald"
                android:elevation="5dp"
                android:gravity="center_vertical"
                android:orientation="horizontal"
                android:padding="14dp">

                <ImageView
                    android:id="@+id/iv_resume_cover"
                    android:layout_width="76dp"
                    android:layout_height="102dp"
                    android:scaleType="fitCenter"
                    android:src="@drawable/ic_cover_chem" />

                <LinearLayout
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="12dp"
                    android:layout_weight="1"
                    android:orientation="vertical">

                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:gravity="center_vertical"
                        android:orientation="horizontal">

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:background="@drawable/pill_mint"
                            android:paddingStart="9dp"
                            android:paddingTop="3dp"
                            android:paddingEnd="9dp"
                            android:paddingBottom="3dp"
                            android:text="أكمل مذاكرتك"
                            android:textColor="?attr/thakerMintText"
                            android:textSize="11sp"
                            android:textStyle="bold" />

                        <View
                            android:layout_width="0dp"
                            android:layout_height="1dp"
                            android:layout_weight="1" />

                        <TextView
                            android:id="@+id/tv_resume_pct"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="25%"
                            android:textColor="?attr/thakerPrimary"
                            android:textSize="13sp"
                            android:textStyle="bold" />

                        <ImageView
                            android:id="@+id/btn_resume_bookmark"
                            android:layout_width="22dp"
                            android:layout_height="22dp"
                            android:layout_marginStart="8dp"
                            android:clickable="true"
                            android:focusable="true"
                            android:src="@drawable/ic_bookmark_star"
                            android:tint="@color/gold_500" />
                    </LinearLayout>

                    <TextView
                        android:id="@+id/tv_resume_subject"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="5dp"
                        android:text="الكيمياء — الثالث الثانوي"
                        android:textColor="?attr/thakerTextPrimary"
                        android:textSize="16sp"
                        android:textStyle="bold" />

                    <TextView
                        android:id="@+id/tv_resume_unit"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="2dp"
                        android:ellipsize="end"
                        android:maxLines="1"
                        android:text="ابدأ القراءة والتفاعل مع المنهج"
                        android:textColor="?attr/thakerTextSecondary"
                        android:textSize="12sp" />

                    <ProgressBar
                        android:id="@+id/pb_resume"
                        style="?android:attr/progressBarStyleHorizontal"
                        android:layout_width="match_parent"
                        android:layout_height="7dp"
                        android:layout_marginTop="8dp"
                        android:max="100"
                        android:progress="25"
                        android:progressDrawable="@drawable/progress_mini_emerald" />

                    <Button
                        android:id="@+id/btn_resume_book"
                        android:layout_width="match_parent"
                        android:layout_height="40dp"
                        android:layout_marginTop="10dp"
                        android:background="@drawable/btn_primary"
                        android:text="متابعة المذاكرة"
                        android:textColor="@color/white"
                        android:textSize="13sp"
                        android:textStyle="bold" />
                </LinearLayout>
            </LinearLayout>

            <!-- Study Quick Actions Row -->
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginStart="16dp"
                android:layout_marginTop="14dp"
                android:layout_marginEnd="16dp"
                android:orientation="horizontal">

                <LinearLayout
                    android:id="@+id/btn_quick_progress"
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_marginEnd="8dp"
                    android:layout_weight="1"
                    android:background="@drawable/card_surface"
                    android:clickable="true"
                    android:elevation="2dp"
                    android:focusable="true"
                    android:gravity="center"
                    android:orientation="vertical"
                    android:padding="12dp">

                    <ImageView
                        android:layout_width="24dp"
                        android:layout_height="24dp"
                        android:src="@drawable/ic_trophy"
                        android:tint="@color/gold_500" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="6dp"
                        android:text="تقدمي"
                        android:textColor="?attr/thakerTextPrimary"
                        android:textSize="12sp"
                        android:textStyle="bold" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/btn_quick_mistakes"
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_marginEnd="8dp"
                    android:layout_weight="1"
                    android:background="@drawable/card_surface"
                    android:clickable="true"
                    android:elevation="2dp"
                    android:focusable="true"
                    android:gravity="center"
                    android:orientation="vertical"
                    android:padding="12dp">

                    <ImageView
                        android:layout_width="24dp"
                        android:layout_height="24dp"
                        android:src="@drawable/ic_mistake_refresh"
                        android:tint="@color/rose_500" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="6dp"
                        android:text="بنك الأخطاء"
                        android:textColor="?attr/thakerTextPrimary"
                        android:textSize="12sp"
                        android:textStyle="bold" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/btn_quick_summary"
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_weight="1"
                    android:background="@drawable/card_surface"
                    android:clickable="true"
                    android:elevation="2dp"
                    android:focusable="true"
                    android:gravity="center"
                    android:orientation="vertical"
                    android:padding="12dp">

                    <ImageView
                        android:layout_width="24dp"
                        android:layout_height="24dp"
                        android:src="@drawable/ic_summary_notes"
                        android:tint="?attr/thakerPrimary" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="6dp"
                        android:text="الملخصات"
                        android:textColor="?attr/thakerTextPrimary"
                        android:textSize="12sp"
                        android:textStyle="bold" />
                </LinearLayout>
            </LinearLayout>

            <!-- Daily Quiz Goal Strip -->
            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginStart="16dp"
                android:layout_marginTop="12dp"
                android:layout_marginEnd="16dp"
                android:background="@drawable/card_cream_tint"
                android:gravity="center_vertical"
                android:orientation="horizontal"
                android:padding="12dp">

                <ImageView
                    android:layout_width="22dp"
                    android:layout_height="22dp"
                    android:layout_marginEnd="10dp"
                    android:src="@drawable/ic_target_goal"
                    android:tint="?attr/thakerGoldText" />

                <LinearLayout
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_weight="1"
                    android:orientation="vertical">

                    <TextView
                        android:id="@+id/tv_home_goal_progress"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="الهدف اليومي: 0 من 20 سؤالاً"
                        android:textColor="?attr/thakerTextPrimary"
                        android:textSize="13sp"
                        android:textStyle="bold" />

                    <ProgressBar
                        android:id="@+id/pb_home_goal"
                        style="?android:attr/progressBarStyleHorizontal"
                        android:layout_width="match_parent"
                        android:layout_height="6dp"
                        android:layout_marginTop="6dp"
                        android:max="100"
                        android:progress="0"
                        android:progressDrawable="@drawable/progress_mini_emerald" />
                </LinearLayout>
            </LinearLayout>

            <!-- Grade 12 Interactive Section -->
            <LinearLayout
                android:id="@+id/ll_grade12_section"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="18dp"
                android:orientation="vertical"
                android:paddingStart="16dp"
                android:paddingEnd="16dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="مواد الثالث الثانوي التفاعلية (12 مادة)"
                    android:textColor="?attr/thakerTextPrimary"
                    android:textSize="17sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:id="@+id/ll_grade12_cards"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="10dp"
                    android:orientation="vertical" />
            </LinearLayout>

            <!-- Grade 9 Section -->
            <LinearLayout
                android:id="@+id/ll_grade9_section"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="18dp"
                android:orientation="vertical"
                android:paddingStart="16dp"
                android:paddingEnd="16dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="مواد الصف التاسع الأساسي"
                    android:textColor="?attr/thakerTextPrimary"
                    android:textSize="17sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:id="@+id/ll_grade9_cards"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="10dp"
                    android:orientation="vertical" />
            </LinearLayout>
        </LinearLayout>
    </ScrollView>

    <!-- ===================== TAB 2: SUBJECTS ===================== -->
    <LinearLayout
        android:id="@+id/view_subjects"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical"
        android:paddingBottom="88dp"
        android:visibility="gone">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@drawable/bg_emerald_header_curved"
            android:orientation="vertical"
            android:paddingStart="18dp"
            android:paddingTop="20dp"
            android:paddingEnd="18dp"
            android:paddingBottom="24dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="جميع المواد الدراسية"
                android:textColor="@color/white"
                android:textSize="22sp"
                android:textStyle="bold" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="4dp"
                android:text="اختر أي مادة لفتح الوحدات، الملخصات والاختبارات"
                android:textColor="@color/emerald_100"
                android:textSize="13sp" />
        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="46dp"
            android:layout_marginStart="16dp"
            android:layout_marginTop="-16dp"
            android:layout_marginEnd="16dp"
            android:background="@drawable/bg_search_box"
            android:elevation="6dp"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingStart="14dp"
            android:paddingEnd="12dp">

            <ImageView
                android:layout_width="18dp"
                android:layout_height="18dp"
                android:src="@drawable/ic_search"
                android:tint="?attr/thakerTextMuted" />

            <EditText
                android:id="@+id/et_search_subjects"
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_marginStart="8dp"
                android:layout_weight="1"
                android:background="@null"
                android:hint="ابحث باسم المادة (فيزياء، قرآن، نحو...)"
                android:inputType="text"
                android:textColor="?attr/thakerTextPrimary"
                android:textSize="14sp" />

            <ImageView
                android:id="@+id/btn_clear_search_subjects"
                android:layout_width="20dp"
                android:layout_height="20dp"
                android:clickable="true"
                android:focusable="true"
                android:src="@drawable/ic_close"
                android:tint="?attr/thakerTextMuted"
                android:visibility="gone" />
        </LinearLayout>

        <HorizontalScrollView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="10dp"
            android:paddingStart="16dp"
            android:paddingEnd="16dp"
            android:scrollbars="none">

            <LinearLayout
                android:id="@+id/ll_subjects_filter_chips"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:orientation="horizontal" />
        </HorizontalScrollView>

        <ScrollView
            android:layout_width="match_parent"
            android:layout_height="0dp"
            android:layout_marginTop="8dp"
            android:layout_weight="1"
            android:paddingStart="16dp"
            android:paddingEnd="16dp">

            <LinearLayout
                android:id="@+id/ll_subjects_list"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical"
                android:paddingBottom="24dp" />
        </ScrollView>
    </LinearLayout>

    <!-- ===================== TAB 3: LIBRARY ===================== -->
    <LinearLayout
        android:id="@+id/view_library"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical"
        android:paddingBottom="88dp"
        android:visibility="gone">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@drawable/bg_emerald_header_curved"
            android:orientation="vertical"
            android:paddingStart="18dp"
            android:paddingTop="20dp"
            android:paddingEnd="18dp"
            android:paddingBottom="24dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="مكتبة الكتب والمختبرات"
                android:textColor="@color/white"
                android:textSize="22sp"
                android:textStyle="bold" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="4dp"
                android:text="14 كتاباً تفاعلياً ومختبرات 3D جاهزة بدون إنترنت"
                android:textColor="@color/emerald_100"
                android:textSize="13sp" />
        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="46dp"
            android:layout_marginStart="16dp"
            android:layout_marginTop="-16dp"
            android:layout_marginEnd="16dp"
            android:background="@drawable/bg_search_box"
            android:elevation="6dp"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingStart="14dp"
            android:paddingEnd="12dp">

            <ImageView
                android:layout_width="18dp"
                android:layout_height="18dp"
                android:src="@drawable/ic_search"
                android:tint="?attr/thakerTextMuted" />

            <EditText
                android:id="@+id/et_search_library"
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_marginStart="8dp"
                android:layout_weight="1"
                android:background="@null"
                android:hint="ابحث في الكتب أو المختبرات..."
                android:inputType="text"
                android:textColor="?attr/thakerTextPrimary"
                android:textSize="14sp" />

            <ImageView
                android:id="@+id/btn_clear_search_library"
                android:layout_width="20dp"
                android:layout_height="20dp"
                android:clickable="true"
                android:focusable="true"
                android:src="@drawable/ic_close"
                android:tint="?attr/thakerTextMuted"
                android:visibility="gone" />
        </LinearLayout>

        <HorizontalScrollView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="10dp"
            android:paddingStart="16dp"
            android:paddingEnd="16dp"
            android:scrollbars="none">

            <LinearLayout
                android:id="@+id/ll_library_filter_chips"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:orientation="horizontal" />
        </HorizontalScrollView>

        <ScrollView
            android:layout_width="match_parent"
            android:layout_height="0dp"
            android:layout_marginTop="8dp"
            android:layout_weight="1"
            android:paddingStart="16dp"
            android:paddingEnd="16dp">

            <LinearLayout
                android:id="@+id/ll_library_list"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical"
                android:paddingBottom="24dp" />
        </ScrollView>
    </LinearLayout>

    <!-- ===================== TAB 4: BOOKMARKS ===================== -->
    <LinearLayout
        android:id="@+id/view_bookmarks"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical"
        android:paddingBottom="88dp"
        android:visibility="gone">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@drawable/bg_emerald_header_curved"
            android:orientation="vertical"
            android:paddingStart="18dp"
            android:paddingTop="20dp"
            android:paddingEnd="18dp"
            android:paddingBottom="24dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="المحفوظات والمفضلة"
                android:textColor="@color/white"
                android:textSize="22sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/tv_bookmarks_count"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="4dp"
                android:text="الصفحات والدروس المحفوظة للعودة السريعة"
                android:textColor="@color/emerald_100"
                android:textSize="13sp" />
        </LinearLayout>

        <ScrollView
            android:layout_width="match_parent"
            android:layout_height="0dp"
            android:layout_weight="1"
            android:padding="16dp">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical">

                <LinearLayout
                    android:id="@+id/ll_bookmarks_empty"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="24dp"
                    android:gravity="center"
                    android:orientation="vertical"
                    android:padding="20dp"
                    android:visibility="gone">

                    <ImageView
                        android:layout_width="180dp"
                        android:layout_height="150dp"
                        android:src="@drawable/illus_empty_bookmarks" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="12dp"
                        android:text="لا توجد محفوظات بعد"
                        android:textColor="?attr/thakerTextPrimary"
                        android:textSize="18sp"
                        android:textStyle="bold" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="6dp"
                        android:gravity="center"
                        android:text="احفظ صفحاتك المهمة أثناء المذاكرة أو من بطاقة الاستكمال لتصل إليها بضغطة واحدة."
                        android:textColor="?attr/thakerTextSecondary"
                        android:textSize="13sp" />

                    <Button
                        android:id="@+id/btn_explore_books"
                        android:layout_width="wrap_content"
                        android:layout_height="44dp"
                        android:layout_marginTop="16dp"
                        android:background="@drawable/btn_primary"
                        android:paddingStart="24dp"
                        android:paddingEnd="24dp"
                        android:text="تصفح المكتبة الآن"
                        android:textColor="@color/white"
                        android:textSize="14sp"
                        android:textStyle="bold" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/ll_bookmarks_list"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="vertical" />
            </LinearLayout>
        </ScrollView>
    </LinearLayout>

    <!-- ===================== TAB 5: SETTINGS ===================== -->
    <ScrollView
        android:id="@+id/view_settings"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:clipToPadding="false"
        android:paddingBottom="102dp"
        android:visibility="gone">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:background="@drawable/bg_emerald_header_curved"
                android:gravity="center_vertical"
                android:orientation="horizontal"
                android:paddingStart="20dp"
                android:paddingTop="24dp"
                android:paddingEnd="20dp"
                android:paddingBottom="28dp">

                <ImageView
                    android:layout_width="64dp"
                    android:layout_height="64dp"
                    android:src="@drawable/avatar_student" />

                <LinearLayout
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="14dp"
                    android:layout_weight="1"
                    android:orientation="vertical">

                    <TextView
                        android:id="@+id/tv_settings_name"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="بطل ذاكر"
                        android:textColor="@color/white"
                        android:textSize="20sp"
                        android:textStyle="bold" />

                    <TextView
                        android:id="@+id/tv_settings_stage"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="2dp"
                        android:text="المرحلة: الثالث الثانوي"
                        android:textColor="@color/emerald_100"
                        android:textSize="13sp" />
                </LinearLayout>

                <TextView
                    android:id="@+id/btn_edit_profile"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:background="@drawable/btn_glass_pill"
                    android:clickable="true"
                    android:focusable="true"
                    android:paddingStart="14dp"
                    android:paddingTop="7dp"
                    android:paddingEnd="14dp"
                    android:paddingBottom="7dp"
                    android:text="تعديل الاسم"
                    android:textColor="@color/white"
                    android:textSize="12sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical"
                android:padding="16dp">

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:background="@drawable/card_surface"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:padding="16dp">

                    <ImageView
                        android:layout_width="24dp"
                        android:layout_height="24dp"
                        android:layout_marginEnd="12dp"
                        android:src="@drawable/ic_moon"
                        android:tint="?attr/thakerPrimary" />

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:orientation="vertical">

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="الوضع الليلي المريح للعين"
                            android:textColor="?attr/thakerTextPrimary"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="تصميم داكن أنيق للمذاكرة الليلية"
                            android:textColor="?attr/thakerTextSecondary"
                            android:textSize="12sp" />
                    </LinearLayout>

                    <Switch
                        android:id="@+id/switch_dark"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/btn_stage_settings"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/card_surface"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:padding="16dp">

                    <ImageView
                        android:layout_width="24dp"
                        android:layout_height="24dp"
                        android:layout_marginEnd="12dp"
                        android:src="@drawable/ic_sliders"
                        android:tint="?attr/thakerPrimary" />

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:orientation="vertical">

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="تبديل المرحلة الدراسية"
                            android:textColor="?attr/thakerTextPrimary"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="الثالث الثانوي أو الصف التاسع الأساسي"
                            android:textColor="?attr/thakerTextSecondary"
                            android:textSize="12sp" />
                    </LinearLayout>

                    <ImageView
                        android:layout_width="20dp"
                        android:layout_height="20dp"
                        android:src="@drawable/ic_chevron_left"
                        android:tint="?attr/thakerTextMuted" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/btn_edit_days"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/card_surface"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:padding="16dp">

                    <ImageView
                        android:layout_width="24dp"
                        android:layout_height="24dp"
                        android:layout_marginEnd="12dp"
                        android:src="@drawable/ic_calendar"
                        android:tint="@color/gold_500" />

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:orientation="vertical">

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="تعديل موعد الامتحان"
                            android:textColor="?attr/thakerTextPrimary"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <TextView
                            android:id="@+id/tv_setting_days"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="المتبقي: 45 يوماً"
                            android:textColor="?attr/thakerTextSecondary"
                            android:textSize="12sp" />
                    </LinearLayout>

                    <ImageView
                        android:layout_width="20dp"
                        android:layout_height="20dp"
                        android:src="@drawable/ic_chevron_left"
                        android:tint="?attr/thakerTextMuted" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/btn_edit_goal"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/card_surface"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:padding="16dp">

                    <ImageView
                        android:layout_width="24dp"
                        android:layout_height="24dp"
                        android:layout_marginEnd="12dp"
                        android:src="@drawable/ic_target_goal"
                        android:tint="?attr/thakerPrimary" />

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:orientation="vertical">

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="الهدف اليومي للأسئلة"
                            android:textColor="?attr/thakerTextPrimary"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <TextView
                            android:id="@+id/tv_setting_goal"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="20 سؤالاً يومياً"
                            android:textColor="?attr/thakerTextSecondary"
                            android:textSize="12sp" />
                    </LinearLayout>

                    <ImageView
                        android:layout_width="20dp"
                        android:layout_height="20dp"
                        android:src="@drawable/ic_chevron_left"
                        android:tint="?attr/thakerTextMuted" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/btn_view_progress_settings"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/card_surface"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:padding="16dp">

                    <ImageView
                        android:layout_width="24dp"
                        android:layout_height="24dp"
                        android:layout_marginEnd="12dp"
                        android:src="@drawable/ic_trophy"
                        android:tint="@color/gold_500" />

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:orientation="vertical">

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="سجل الإنجاز والأوسمة"
                            android:textColor="?attr/thakerTextPrimary"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="عرض التقدم الأسبوعي ونسب الإتقان"
                            android:textColor="?attr/thakerTextSecondary"
                            android:textSize="12sp" />
                    </LinearLayout>

                    <ImageView
                        android:layout_width="20dp"
                        android:layout_height="20dp"
                        android:src="@drawable/ic_chevron_left"
                        android:tint="?attr/thakerTextMuted" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/btn_about_thaker"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="12dp"
                    android:background="@drawable/card_emerald_tint"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center_vertical"
                    android:orientation="horizontal"
                    android:padding="16dp">

                    <ImageView
                        android:layout_width="24dp"
                        android:layout_height="24dp"
                        android:layout_marginEnd="12dp"
                        android:src="@drawable/ic_sparkles"
                        android:tint="?attr/thakerPrimary" />

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:orientation="vertical">

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="عن منصة ذاكر التعليمية"
                            android:textColor="?attr/thakerTextPrimary"
                            android:textSize="15sp"
                            android:textStyle="bold" />

                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="إصدار V3 • 14 كتاباً تفاعلياً • بدون إنترنت"
                            android:textColor="?attr/thakerMintText"
                            android:textSize="12sp" />
                    </LinearLayout>
                </LinearLayout>

                <Button
                    android:id="@+id/btn_reset_progress"
                    android:layout_width="match_parent"
                    android:layout_height="48dp"
                    android:layout_marginTop="20dp"
                    android:background="@drawable/pill_rose"
                    android:text="إعادة ضبط التقدم والإحصائيات"
                    android:textColor="?attr/thakerRoseText"
                    android:textSize="14sp"
                    android:textStyle="bold" />
            </LinearLayout>
        </LinearLayout>
    </ScrollView>

    <!-- Bottom Dock Anchored -->
    <include
        android:id="@+id/dock_container"
        layout="@layout/layout_bottom_dock"
        android:layout_width="match_parent"
        android:layout_height="90dp"
        android:layout_gravity="bottom" />
</FrameLayout>''')

    # 4.5 Subject Activity
    _w(f"{res}/layout/activity_subject.xml", '''<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="?attr/thakerBg"
    android:fillViewport="true"
    android:layoutDirection="rtl">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:paddingBottom="28dp">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@drawable/bg_emerald_header_curved"
            android:orientation="vertical"
            android:paddingStart="18dp"
            android:paddingTop="18dp"
            android:paddingEnd="18dp"
            android:paddingBottom="34dp">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:gravity="center_vertical"
                android:orientation="horizontal">

                <FrameLayout
                    android:id="@+id/btn_back_subject"
                    android:layout_width="40dp"
                    android:layout_height="40dp"
                    android:background="@drawable/bg_glass_circle"
                    android:clickable="true"
                    android:focusable="true">

                    <ImageView
                        android:layout_width="22dp"
                        android:layout_height="22dp"
                        android:layout_gravity="center"
                        android:src="@drawable/ic_back_rtl"
                        android:tint="@color/white" />
                </FrameLayout>

                <TextView
                    android:id="@+id/tv_subject_stage"
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="12dp"
                    android:layout_weight="1"
                    android:text="الثالث الثانوي"
                    android:textColor="@color/emerald_100"
                    android:textSize="13sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tv_subject_progress_pct"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:background="@drawable/btn_glass_pill"
                    android:paddingStart="12dp"
                    android:paddingTop="5dp"
                    android:paddingEnd="12dp"
                    android:paddingBottom="5dp"
                    android:text="إتقان 0%"
                    android:textColor="@color/white"
                    android:textSize="12sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:gravity="center_vertical"
                android:orientation="horizontal">

                <ImageView
                    android:id="@+id/iv_subject_cover"
                    android:layout_width="90dp"
                    android:layout_height="120dp"
                    android:scaleType="fitCenter"
                    android:src="@drawable/ic_cover_chem" />

                <LinearLayout
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="14dp"
                    android:layout_weight="1"
                    android:orientation="vertical">

                    <TextView
                        android:id="@+id/tv_subject_title"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="الكيمياء"
                        android:textColor="@color/white"
                        android:textSize="24sp"
                        android:textStyle="bold" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="4dp"
                        android:text="كتاب تفاعلي، ملخصات ذكية وبنك أسئلة شامل"
                        android:textColor="@color/emerald_100"
                        android:textSize="12sp" />

                    <ProgressBar
                        android:id="@+id/pb_subject_mastery"
                        style="?android:attr/progressBarStyleHorizontal"
                        android:layout_width="match_parent"
                        android:layout_height="7dp"
                        android:layout_marginTop="12dp"
                        android:max="100"
                        android:progress="0"
                        android:progressDrawable="@drawable/progress_mini_emerald" />
                </LinearLayout>
            </LinearLayout>
        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginStart="16dp"
            android:layout_marginTop="-20dp"
            android:layout_marginEnd="16dp"
            android:background="@drawable/card_surface_lg"
            android:elevation="8dp"
            android:orientation="vertical"
            android:padding="14dp">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="horizontal">

                <LinearLayout
                    android:id="@+id/btn_open_book"
                    android:layout_width="0dp"
                    android:layout_height="48dp"
                    android:layout_marginEnd="6dp"
                    android:layout_weight="1"
                    android:background="@drawable/btn_primary"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center"
                    android:orientation="horizontal">

                    <ImageView
                        android:layout_width="18dp"
                        android:layout_height="18dp"
                        android:layout_marginEnd="7dp"
                        android:src="@drawable/ic_book_open"
                        android:tint="@color/white" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="فتح الكتاب"
                        android:textColor="@color/white"
                        android:textSize="14sp"
                        android:textStyle="bold" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/btn_start_quiz"
                    android:layout_width="0dp"
                    android:layout_height="48dp"
                    android:layout_marginStart="6dp"
                    android:layout_weight="1"
                    android:background="@drawable/btn_gold"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center"
                    android:orientation="horizontal">

                    <ImageView
                        android:layout_width="18dp"
                        android:layout_height="18dp"
                        android:layout_marginEnd="7dp"
                        android:src="@drawable/ic_quiz_bolt"
                        android:tint="@color/white" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="اختبر نفسك"
                        android:textColor="@color/white"
                        android:textSize="14sp"
                        android:textStyle="bold" />
                </LinearLayout>
            </LinearLayout>

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:orientation="horizontal">

                <LinearLayout
                    android:id="@+id/btn_open_summary"
                    android:layout_width="0dp"
                    android:layout_height="44dp"
                    android:layout_weight="1"
                    android:background="@drawable/btn_outline_emerald"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center"
                    android:orientation="horizontal">

                    <ImageView
                        android:layout_width="17dp"
                        android:layout_height="17dp"
                        android:layout_marginEnd="7dp"
                        android:src="@drawable/ic_summary_notes"
                        android:tint="?attr/thakerPrimary" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="ملخصات وقوانين"
                        android:textColor="?attr/thakerPrimary"
                        android:textSize="13sp"
                        android:textStyle="bold" />
                </LinearLayout>

                <LinearLayout
                    android:id="@+id/btn_open_lab"
                    android:layout_width="0dp"
                    android:layout_height="44dp"
                    android:layout_marginStart="10dp"
                    android:layout_weight="1"
                    android:background="@drawable/card_emerald_tint"
                    android:clickable="true"
                    android:focusable="true"
                    android:gravity="center"
                    android:orientation="horizontal"
                    android:visibility="gone">

                    <ImageView
                        android:layout_width="17dp"
                        android:layout_height="17dp"
                        android:layout_marginEnd="7dp"
                        android:src="@drawable/ic_flask_3d"
                        android:tint="?attr/thakerPrimary" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="المختبر 3D"
                        android:textColor="?attr/thakerMintText"
                        android:textSize="13sp"
                        android:textStyle="bold" />
                </LinearLayout>
            </LinearLayout>
        </LinearLayout>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="18dp"
            android:layout_marginTop="20dp"
            android:text="فهرس الوحدات والدروس"
            android:textColor="?attr/thakerTextPrimary"
            android:textSize="17sp"
            android:textStyle="bold" />

        <LinearLayout
            android:id="@+id/ll_units_container"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="10dp"
            android:orientation="vertical"
            android:paddingStart="16dp"
            android:paddingEnd="16dp" />
    </LinearLayout>
</ScrollView>''')

    # 4.6 Progress & Analytics Activity
    _w(f"{res}/layout/activity_progress.xml", '''<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="?attr/thakerBg"
    android:layoutDirection="rtl">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:paddingBottom="28dp">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@drawable/bg_emerald_header_curved"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:paddingStart="18dp"
            android:paddingTop="18dp"
            android:paddingEnd="18dp"
            android:paddingBottom="34dp">

            <FrameLayout
                android:id="@+id/btn_back_progress"
                android:layout_width="40dp"
                android:layout_height="40dp"
                android:background="@drawable/bg_glass_circle"
                android:clickable="true"
                android:focusable="true">

                <ImageView
                    android:layout_width="22dp"
                    android:layout_height="22dp"
                    android:layout_gravity="center"
                    android:src="@drawable/ic_back_rtl"
                    android:tint="@color/white" />
            </FrameLayout>

            <LinearLayout
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginStart="12dp"
                android:orientation="vertical">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="تقدمي وإنجازاتي"
                    android:textColor="@color/white"
                    android:textSize="21sp"
                    android:textStyle="bold" />

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="لوحة متابعة الأداء الدراسي والأوسمة"
                    android:textColor="@color/emerald_100"
                    android:textSize="12sp" />
            </LinearLayout>
        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginStart="16dp"
            android:layout_marginTop="-20dp"
            android:layout_marginEnd="16dp"
            android:background="@drawable/card_surface_lg"
            android:elevation="8dp"
            android:gravity="center_vertical"
            android:orientation="horizontal"
            android:padding="18dp">

            <FrameLayout
                android:layout_width="116dp"
                android:layout_height="116dp">

                <com.thaker.app.RingProgressView
                    android:id="@+id/ring_overall"
                    android:layout_width="match_parent"
                    android:layout_height="match_parent" />

                <TextView
                    android:id="@+id/tv_ring_pct"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_gravity="center"
                    android:text="0%"
                    android:textColor="?attr/thakerPrimary"
                    android:textSize="22sp"
                    android:textStyle="bold" />
            </FrameLayout>

            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_marginStart="16dp"
                android:layout_weight="1"
                android:orientation="vertical">

                <TextView
                    android:id="@+id/tv_stats_quizzes"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="الاختبارات المنجزة: 0"
                    android:textColor="?attr/thakerTextPrimary"
                    android:textSize="14sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tv_stats_accuracy"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:text="دقة الإجابات: 0%"
                    android:textColor="?attr/thakerPrimary"
                    android:textSize="14sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tv_stats_streak"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:text="سلسلة النشاط: 1 يوم"
                    android:textColor="?attr/thakerGoldText"
                    android:textSize="13sp"
                    android:textStyle="bold" />
            </LinearLayout>
        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginStart="16dp"
            android:layout_marginTop="14dp"
            android:layout_marginEnd="16dp"
            android:background="@drawable/card_surface"
            android:orientation="vertical"
            android:padding="14dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="نشاط الأسبوع"
                android:textColor="?attr/thakerTextPrimary"
                android:textSize="15sp"
                android:textStyle="bold" />

            <LinearLayout
                android:id="@+id/ll_week_days"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:orientation="horizontal" />
        </LinearLayout>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="18dp"
            android:layout_marginTop="16dp"
            android:text="أوسمة التميز"
            android:textColor="?attr/thakerTextPrimary"
            android:textSize="16sp"
            android:textStyle="bold" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginStart="16dp"
            android:layout_marginTop="10dp"
            android:layout_marginEnd="16dp"
            android:orientation="horizontal">

            <LinearLayout
                android:id="@+id/badge_card_lab"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_marginEnd="6dp"
                android:layout_weight="1"
                android:background="@drawable/card_surface"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="12dp">

                <ImageView
                    android:layout_width="54dp"
                    android:layout_height="54dp"
                    android:src="@drawable/badge_lab" />

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:gravity="center"
                    android:text="باحث المختبر"
                    android:textColor="?attr/thakerTextPrimary"
                    android:textSize="12sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/badge_card_hunter"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_marginEnd="6dp"
                android:layout_weight="1"
                android:background="@drawable/card_surface"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="12dp">

                <ImageView
                    android:layout_width="54dp"
                    android:layout_height="54dp"
                    android:src="@drawable/badge_hunter" />

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:gravity="center"
                    android:text="بطل الاختبارات"
                    android:textColor="?attr/thakerTextPrimary"
                    android:textSize="12sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <LinearLayout
                android:id="@+id/badge_card_streak"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:background="@drawable/card_surface"
                android:gravity="center"
                android:orientation="vertical"
                android:padding="12dp">

                <ImageView
                    android:layout_width="54dp"
                    android:layout_height="54dp"
                    android:src="@drawable/badge_streak" />

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:gravity="center"
                    android:text="المثابر الذهبي"
                    android:textColor="?attr/thakerTextPrimary"
                    android:textSize="12sp"
                    android:textStyle="bold" />
            </LinearLayout>
        </LinearLayout>

        <Button
            android:id="@+id/btn_review_mistakes"
            android:layout_width="match_parent"
            android:layout_height="48dp"
            android:layout_marginStart="16dp"
            android:layout_marginTop="14dp"
            android:layout_marginEnd="16dp"
            android:background="@drawable/pill_rose"
            android:text="مراجعة بنك الأخطاء الآن"
            android:textColor="?attr/thakerRoseText"
            android:textSize="14sp"
            android:textStyle="bold" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="18dp"
            android:layout_marginTop="18dp"
            android:text="مستوى الإتقان في كل مادة"
            android:textColor="?attr/thakerTextPrimary"
            android:textSize="16sp"
            android:textStyle="bold" />

        <LinearLayout
            android:id="@+id/ll_mastery_list"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="10dp"
            android:orientation="vertical"
            android:paddingStart="16dp"
            android:paddingEnd="16dp" />
    </LinearLayout>
</ScrollView>''')

    # 4.7 Summary Activity
    _w(f"{res}/layout/activity_summary.xml", '''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="?attr/thakerBg"
    android:layoutDirection="rtl"
    android:orientation="vertical">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:background="@drawable/bg_emerald_header_curved"
        android:gravity="center_vertical"
        android:orientation="horizontal"
        android:paddingStart="18dp"
        android:paddingTop="18dp"
        android:paddingEnd="18dp"
        android:paddingBottom="24dp">

        <FrameLayout
            android:id="@+id/btn_back_summary"
            android:layout_width="40dp"
            android:layout_height="40dp"
            android:background="@drawable/bg_glass_circle"
            android:clickable="true"
            android:focusable="true">

            <ImageView
                android:layout_width="22dp"
                android:layout_height="22dp"
                android:layout_gravity="center"
                android:src="@drawable/ic_back_rtl"
                android:tint="@color/white" />
        </FrameLayout>

        <ImageView
            android:id="@+id/iv_summary_cover"
            android:layout_width="44dp"
            android:layout_height="56dp"
            android:layout_marginStart="10dp"
            android:scaleType="fitCenter"
            android:src="@drawable/ic_cover_chem" />

        <LinearLayout
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginStart="10dp"
            android:layout_weight="1"
            android:orientation="vertical">

            <TextView
                android:id="@+id/tv_summary_title"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="ملخصات وقوانين"
                android:textColor="@color/white"
                android:textSize="18sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/tv_summary_subtitle"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="أهم المفاهيم المركزة قبل الامتحان"
                android:textColor="@color/emerald_100"
                android:textSize="12sp" />
        </LinearLayout>

        <TextView
            android:id="@+id/btn_summary_open_book"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:background="@drawable/btn_glass_pill"
            android:clickable="true"
            android:focusable="true"
            android:paddingStart="12dp"
            android:paddingTop="6dp"
            android:paddingEnd="12dp"
            android:paddingBottom="6dp"
            android:text="الكتاب"
            android:textColor="@color/white"
            android:textSize="12sp"
            android:textStyle="bold" />
    </LinearLayout>

    <ScrollView
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:padding="16dp">

        <LinearLayout
            android:id="@+id/ll_summary_cards"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:paddingBottom="24dp" />
    </ScrollView>
</LinearLayout>''')

    # 4.8 Quiz Activity
    _w(f"{res}/layout/activity_quiz.xml", '''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="?attr/thakerBg"
    android:layoutDirection="rtl"
    android:orientation="vertical">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:background="@drawable/bg_emerald_header_curved"
        android:orientation="vertical"
        android:paddingStart="18dp"
        android:paddingTop="18dp"
        android:paddingEnd="18dp"
        android:paddingBottom="22dp">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:gravity="center_vertical"
            android:orientation="horizontal">

            <FrameLayout
                android:id="@+id/btn_back_quiz"
                android:layout_width="40dp"
                android:layout_height="40dp"
                android:background="@drawable/bg_glass_circle"
                android:clickable="true"
                android:focusable="true">

                <ImageView
                    android:layout_width="22dp"
                    android:layout_height="22dp"
                    android:layout_gravity="center"
                    android:src="@drawable/ic_back_rtl"
                    android:tint="@color/white" />
            </FrameLayout>

            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_marginStart="12dp"
                android:layout_weight="1"
                android:orientation="vertical">

                <TextView
                    android:id="@+id/tv_quiz_subject"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="اختبار الكيمياء"
                    android:textColor="@color/white"
                    android:textSize="18sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tv_quiz_counter"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="السؤال 1 من 5"
                    android:textColor="@color/emerald_100"
                    android:textSize="12sp" />
            </LinearLayout>

            <TextView
                android:id="@+id/tv_quiz_score_live"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:background="@drawable/btn_glass_pill"
                android:paddingStart="12dp"
                android:paddingTop="5dp"
                android:paddingEnd="12dp"
                android:paddingBottom="5dp"
                android:text="0 نقطة"
                android:textColor="@color/gold_light"
                android:textSize="12sp"
                android:textStyle="bold" />
        </LinearLayout>

        <ProgressBar
            android:id="@+id/pb_quiz"
            style="?android:attr/progressBarStyleHorizontal"
            android:layout_width="match_parent"
            android:layout_height="6dp"
            android:layout_marginTop="14dp"
            android:max="100"
            android:progress="20"
            android:progressDrawable="@drawable/progress_mini_emerald" />
    </LinearLayout>

    <ScrollView
        android:id="@+id/ll_quiz_play"
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:padding="16dp">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:paddingBottom="24dp">

            <TextView
                android:id="@+id/tv_question"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:background="@drawable/card_surface_lg"
                android:elevation="4dp"
                android:lineSpacingExtra="6dp"
                android:padding="20dp"
                android:text="السؤال..."
                android:textColor="?attr/thakerTextPrimary"
                android:textSize="18sp"
                android:textStyle="bold" />

            <LinearLayout
                android:id="@+id/ll_options"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:orientation="vertical" />

            <LinearLayout
                android:id="@+id/box_explain"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="14dp"
                android:background="@drawable/card_cream_tint"
                android:orientation="vertical"
                android:padding="16dp"
                android:visibility="gone">

                <TextView
                    android:id="@+id/tv_explain_title"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="التوضيح العلمي"
                    android:textColor="?attr/thakerGoldText"
                    android:textSize="14sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/tv_explain_body"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="6dp"
                    android:lineSpacingExtra="5dp"
                    android:textColor="?attr/thakerTextPrimary"
                    android:textSize="14sp" />
            </LinearLayout>

            <Button
                android:id="@+id/btn_next_q"
                android:layout_width="match_parent"
                android:layout_height="52dp"
                android:layout_marginTop="16dp"
                android:background="@drawable/btn_primary"
                android:text="السؤال التالي"
                android:textColor="@color/white"
                android:textSize="15sp"
                android:textStyle="bold"
                android:visibility="gone" />
        </LinearLayout>
    </ScrollView>

    <ScrollView
        android:id="@+id/ll_quiz_result"
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:padding="20dp"
        android:visibility="gone">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@drawable/card_featured_emerald"
            android:elevation="6dp"
            android:gravity="center_horizontal"
            android:orientation="vertical"
            android:padding="24dp">

            <FrameLayout
                android:layout_width="144dp"
                android:layout_height="144dp">

                <com.thaker.app.RingProgressView
                    android:id="@+id/ring_quiz_score"
                    android:layout_width="match_parent"
                    android:layout_height="match_parent" />

                <TextView
                    android:id="@+id/tv_result_pct"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_gravity="center"
                    android:text="100%"
                    android:textColor="?attr/thakerPrimary"
                    android:textSize="28sp"
                    android:textStyle="bold" />
            </FrameLayout>

            <TextView
                android:id="@+id/tv_result_title"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:gravity="center"
                android:text="أحسنت! أداء رائع"
                android:textColor="?attr/thakerTextPrimary"
                android:textSize="22sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/tv_result_subtitle"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp"
                android:gravity="center"
                android:text="واصل التدريب لتثبيت المعلومات الكاملة"
                android:textColor="?attr/thakerTextSecondary"
                android:textSize="14sp" />

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="20dp"
                android:orientation="horizontal">

                <LinearLayout
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_marginEnd="6dp"
                    android:layout_weight="1"
                    android:background="@drawable/pill_mint"
                    android:gravity="center"
                    android:orientation="vertical"
                    android:padding="12dp">

                    <TextView
                        android:id="@+id/tv_result_correct"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="5"
                        android:textColor="?attr/thakerMintText"
                        android:textSize="20sp"
                        android:textStyle="bold" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="إجابة صحيحة"
                        android:textColor="?attr/thakerMintText"
                        android:textSize="12sp" />
                </LinearLayout>

                <LinearLayout
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="6dp"
                    android:layout_weight="1"
                    android:background="@drawable/pill_rose"
                    android:gravity="center"
                    android:orientation="vertical"
                    android:padding="12dp">

                    <TextView
                        android:id="@+id/tv_result_wrong"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="0"
                        android:textColor="?attr/thakerRoseText"
                        android:textSize="20sp"
                        android:textStyle="bold" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="للتركيز لاحقاً"
                        android:textColor="?attr/thakerRoseText"
                        android:textSize="12sp" />
                </LinearLayout>
            </LinearLayout>

            <Button
                android:id="@+id/btn_result_review_mistakes"
                android:layout_width="match_parent"
                android:layout_height="46dp"
                android:layout_marginTop="18dp"
                android:background="@drawable/pill_rose"
                android:text="مراجعة الأخطاء"
                android:textColor="?attr/thakerRoseText"
                android:textSize="14sp"
                android:textStyle="bold"
                android:visibility="gone" />

            <Button
                android:id="@+id/btn_result_retry"
                android:layout_width="match_parent"
                android:layout_height="50dp"
                android:layout_marginTop="14dp"
                android:background="@drawable/btn_primary"
                android:text="إعادة الاختبار"
                android:textColor="@color/white"
                android:textSize="15sp"
                android:textStyle="bold" />

            <Button
                android:id="@+id/btn_result_done"
                android:layout_width="match_parent"
                android:layout_height="48dp"
                android:layout_marginTop="10dp"
                android:background="@drawable/btn_outline_emerald"
                android:text="العودة للمادة"
                android:textColor="?attr/thakerPrimary"
                android:textSize="14sp"
                android:textStyle="bold" />
        </LinearLayout>
    </ScrollView>
</LinearLayout>''')

    # 4.9 BookViewerActivity Layout (ALL 13 BookViewerActivity.java IDs preserved!)
    _w(f"{res}/layout/activity_book_viewer.xml", '''<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="?attr/thakerBg"
    android:layoutDirection="rtl">

    <ImageView
        android:id="@+id/pdf_image_view"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:scaleType="matrix" />

    <ProgressBar
        android:id="@+id/pdf_progress"
        android:layout_width="48dp"
        android:layout_height="48dp"
        android:layout_gravity="center"
        android:visibility="gone" />

    <LinearLayout
        android:id="@+id/top_toolbar"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_gravity="top"
        android:layout_marginStart="12dp"
        android:layout_marginTop="12dp"
        android:layout_marginEnd="12dp"
        android:background="@drawable/toolbar_floating"
        android:elevation="10dp"
        android:gravity="center_vertical"
        android:orientation="horizontal"
        android:padding="10dp">

        <ImageButton
            android:id="@+id/btn_back_viewer"
            android:layout_width="38dp"
            android:layout_height="38dp"
            android:background="@drawable/bg_toolbar_btn"
            android:contentDescription="رجوع"
            android:padding="8dp"
            android:src="@drawable/ic_back_rtl"
            android:tint="@color/white" />

        <LinearLayout
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginStart="10dp"
            android:layout_weight="1"
            android:orientation="vertical">

            <TextView
                android:id="@+id/tv_viewer_book_title"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:ellipsize="end"
                android:maxLines="1"
                android:text="الكتاب المدرسي"
                android:textColor="@color/white"
                android:textSize="15sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/tv_viewer_unit_name"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:ellipsize="end"
                android:maxLines="1"
                android:text="الوحدة الأولى"
                android:textColor="@color/emerald_200"
                android:textSize="11sp" />
        </LinearLayout>

        <ImageButton
            android:id="@+id/btn_open_unit_index"
            android:layout_width="38dp"
            android:layout_height="38dp"
            android:layout_marginEnd="6dp"
            android:background="@drawable/bg_toolbar_btn"
            android:contentDescription="الفهرس"
            android:padding="8dp"
            android:src="@drawable/ic_index_list"
            android:tint="@color/white" />

        <ImageButton
            android:id="@+id/btn_reset_zoom"
            android:layout_width="38dp"
            android:layout_height="38dp"
            android:background="@drawable/bg_toolbar_btn"
            android:contentDescription="إعادة ضبط التكبير"
            android:padding="8dp"
            android:src="@drawable/ic_zoom_reset"
            android:tint="@color/white" />
    </LinearLayout>

    <LinearLayout
        android:id="@+id/bottom_toolbar"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_gravity="bottom"
        android:layout_marginStart="12dp"
        android:layout_marginEnd="12dp"
        android:layout_marginBottom="14dp"
        android:background="@drawable/toolbar_floating"
        android:elevation="10dp"
        android:orientation="vertical"
        android:padding="10dp">

        <SeekBar
            android:id="@+id/page_seekbar"
            android:layout_width="match_parent"
            android:layout_height="wrap_content" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="4dp"
            android:gravity="center_vertical"
            android:orientation="horizontal">

            <TextView
                android:id="@+id/btn_prev_page"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:background="@drawable/bg_toolbar_btn"
                android:clickable="true"
                android:focusable="true"
                android:paddingStart="12dp"
                android:paddingTop="6dp"
                android:paddingEnd="12dp"
                android:paddingBottom="6dp"
                android:text="السابق"
                android:textColor="@color/white"
                android:textSize="12sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/tv_page_indicator"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:gravity="center"
                android:text="1 / 100"
                android:textColor="@color/white"
                android:textSize="13sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/btn_next_page"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:background="@drawable/bg_toolbar_btn"
                android:clickable="true"
                android:focusable="true"
                android:paddingStart="12dp"
                android:paddingTop="6dp"
                android:paddingEnd="12dp"
                android:paddingBottom="6dp"
                android:text="التالي"
                android:textColor="@color/white"
                android:textSize="12sp"
                android:textStyle="bold" />
        </LinearLayout>
    </LinearLayout>
</FrameLayout>''')

    # 4.10 WebView / 3D Lab Activity Layout
    _w(f"{res}/layout/activity_lab.xml", '''<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="?attr/thakerBg"
    android:layoutDirection="rtl">

    <WebView
        android:id="@+id/lab_webview"
        android:layout_width="match_parent"
        android:layout_height="match_parent" />

    <LinearLayout
        android:id="@+id/lab_top_bar"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_gravity="top"
        android:layout_marginStart="12dp"
        android:layout_marginTop="10dp"
        android:layout_marginEnd="12dp"
        android:background="@drawable/toolbar_floating"
        android:elevation="12dp"
        android:gravity="center_vertical"
        android:orientation="horizontal"
        android:padding="8dp">

        <ImageButton
            android:id="@+id/btn_back_lab"
            android:layout_width="36dp"
            android:layout_height="36dp"
            android:background="@drawable/bg_toolbar_btn"
            android:contentDescription="رجوع"
            android:padding="7dp"
            android:src="@drawable/ic_back_rtl"
            android:tint="@color/white" />

        <TextView
            android:id="@+id/tv_lab_title"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginStart="10dp"
            android:layout_weight="1"
            android:ellipsize="end"
            android:maxLines="1"
            android:text="الكتاب التفاعلي"
            android:textColor="@color/white"
            android:textSize="14sp"
            android:textStyle="bold" />

        <ImageButton
            android:id="@+id/btn_lab_reload"
            android:layout_width="36dp"
            android:layout_height="36dp"
            android:background="@drawable/bg_toolbar_btn"
            android:contentDescription="تحديث"
            android:padding="7dp"
            android:src="@drawable/ic_mistake_refresh"
            android:tint="@color/emerald_200" />
    </LinearLayout>

    <ProgressBar
        android:id="@+id/lab_progress"
        style="?android:attr/progressBarStyleHorizontal"
        android:layout_width="match_parent"
        android:layout_height="4dp"
        android:layout_gravity="top"
        android:indeterminate="true"
        android:visibility="gone" />
</FrameLayout>''')

    # 5. AndroidManifest.xml (Adaptive RTL + Pure API 24+ Hardware Accelerated)
    _w(f"{base_dir}/AndroidManifest.xml", '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.thaker.app"
    android:versionCode="4"
    android:versionName="3.5.0">

    <uses-sdk android:minSdkVersion="24" android:targetSdkVersion="34" />

    <application
        android:allowBackup="true"
        android:hardwareAccelerated="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/AppTheme">

        <activity
            android:name=".SplashActivity"
            android:exported="true"
            android:screenOrientation="portrait"
            android:theme="@style/AppTheme.Splash">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <activity
            android:name=".OnboardingActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <activity
            android:name=".MainActivity"
            android:exported="false"
            android:screenOrientation="portrait"
            android:windowSoftInputMode="adjustPan" />

        <activity
            android:name=".SubjectActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <activity
            android:name=".ProgressActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <activity
            android:name=".SummaryActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <activity
            android:name=".QuizActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <activity
            android:name=".BookViewerActivity"
            android:exported="false"
            android:configChanges="orientation|screenSize" />

        <activity
            android:name=".LabActivity"
            android:exported="false"
            android:configChanges="orientation|screenSize|keyboardHidden" />
    </application>
</manifest>''')

    print("✓ Wrote V2/V3 flagship Android themes, vectors, and layouts.")
