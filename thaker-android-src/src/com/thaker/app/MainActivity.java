package com.thaker.app;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.os.Bundle;
import android.text.Editable;
import android.text.TextWatcher;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.Switch;
import android.widget.TextView;
import android.widget.Toast;
import org.json.JSONArray;
import org.json.JSONObject;

public class MainActivity extends Activity {
    private int currentTabId = R.id.nav_home;
    private String homeStageView = "sec";
    private String subjFilterCat = "all";
    private String libFilterCat = "all";
    private String subjSearchQ = "";
    private String libSearchQ = "";

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeUtil.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        FontUtil.applyArabicFont(this);
        ThakerStore.recordDailyActivity(this);

        homeStageView = ThakerStore.getStage(this);

        NavBarHelper.setup(this, R.id.nav_home, this::switchTab);
        setupHeaderActions();
        setupHeroLabs();
        setupStageSwitcher();
        setupSearchAndFilters();
        setupSettingsView();
        refreshAllDynamicViews();
    }

    @Override
    protected void onResume() {
        super.onResume();
        refreshAllDynamicViews();
    }

    private void switchTab(int tabId) {
        currentTabId = tabId;
        int[] viewIds = { R.id.view_home, R.id.view_subjects, R.id.view_library, R.id.view_bookmarks, R.id.view_settings };
        int[] tabIds  = { R.id.nav_home,  R.id.nav_subjects,  R.id.nav_library,  R.id.nav_bookmarks,  R.id.nav_settings };
        for (int i = 0; i < viewIds.length; i++) {
            View v = findViewById(viewIds[i]);
            if (v != null) v.setVisibility(tabIds[i] == tabId ? View.VISIBLE : View.GONE);
        }
        NavBarHelper.updateActive(this, tabId);
        if (tabId == R.id.nav_bookmarks) populateBookmarks();
        if (tabId == R.id.nav_subjects) populateSubjectsTab();
        if (tabId == R.id.nav_library) populateLibraryTab();
    }

    private void setupHeaderActions() {
        View btnSearch = findViewById(R.id.btn_top_search);
        if (btnSearch != null) btnSearch.setOnClickListener(v -> {
            switchTab(R.id.nav_subjects);
            EditText et = findViewById(R.id.et_search_subjects);
            if (et != null) et.requestFocus();
        });

        View btnProg = findViewById(R.id.btn_top_progress);
        if (btnProg != null) btnProg.setOnClickListener(v -> startActivity(new Intent(this, ProgressActivity.class)));

        View btnDark = findViewById(R.id.btn_top_dark);
        ImageView ivDark = findViewById(R.id.iv_top_dark_icon);
        if (ivDark != null) ivDark.setImageResource(ThakerStore.isDark(this) ? R.drawable.ic_sun : R.drawable.ic_moon);
        if (btnDark != null) btnDark.setOnClickListener(v -> {
            ThakerStore.setDark(this, !ThakerStore.isDark(this));
            recreate();
        });

        View btnCountdown = findViewById(R.id.btn_countdown_pill);
        if (btnCountdown != null) btnCountdown.setOnClickListener(v -> showNumberEditDialog("تحديث الأيام المتبقية للامتحان", ThakerStore.getDaysLeft(this), val -> {
            ThakerStore.setDaysLeft(this, val);
            refreshHeaderAndResume();
        }));

        View qProg = findViewById(R.id.btn_quick_progress);
        if (qProg != null) qProg.setOnClickListener(v -> startActivity(new Intent(this, ProgressActivity.class)));

        View qMistakes = findViewById(R.id.btn_quick_mistakes);
        if (qMistakes != null) qMistakes.setOnClickListener(v -> {
            if (ThakerStore.getMistakes(this).length() == 0) {
                Toast.makeText(this, "رائع! بنك الأخطاء فارغ حالياً", Toast.LENGTH_SHORT).show();
            } else {
                Intent i = new Intent(this, QuizActivity.class);
                i.putExtra("mode", "mistakes");
                startActivity(i);
            }
        });

        View qSummary = findViewById(R.id.btn_quick_summary);
        if (qSummary != null) qSummary.setOnClickListener(v -> {
            String[] res = ThakerStore.getLastResume(this);
            Intent i = new Intent(this, SummaryActivity.class);
            i.putExtra("subject_key", res[0]);
            startActivity(i);
        });

        View btnExplore = findViewById(R.id.btn_explore_books);
        if (btnExplore != null) btnExplore.setOnClickListener(v -> switchTab(R.id.nav_library));
    }

    private void setupHeroLabs() {
        int[][] pills = {
            { R.id.pill_lab_chem, 0 },
            { R.id.pill_lab_phys, 1 },
            { R.id.pill_lab_bio,  2 },
            { R.id.pill_lab_math, 3 }
        };
        final String[] files = { "chem-lab-book.html", "physics-12th-lab.html", "biology-12th-lab.html", "math-12th-lab.html" };
        final String[] titles = { "مختبر الكيمياء ثلاثي الأبعاد", "مختبر الفيزياء ثلاثي الأبعاد", "مختبر الأحياء ثلاثي الأبعاد", "مختبر الرياضيات ثلاثي الأبعاد" };
        for (final int[] p : pills) {
            View v = findViewById(p[0]);
            if (v != null) {
                v.setOnClickListener(view -> SubjectCatalog.openTarget(this, "html", files[p[1]], titles[p[1]]));
            }
        }
    }

    private void setupStageSwitcher() {
        final TextView bSec = findViewById(R.id.btn_home_seg_sec);
        final TextView bPrep = findViewById(R.id.btn_home_seg_prep);
        View.OnClickListener switcher = v -> {
            homeStageView = (v.getId() == R.id.btn_home_seg_sec) ? "sec" : "prep";
            ThakerStore.setStage(this, homeStageView);
            styleStageSwitcher();
            populateHomeSections();
            refreshHeaderAndResume();
        };
        if (bSec != null) bSec.setOnClickListener(switcher);
        if (bPrep != null) bPrep.setOnClickListener(switcher);
        styleStageSwitcher();
    }

    private void styleStageSwitcher() {
        TextView bSec = findViewById(R.id.btn_home_seg_sec);
        TextView bPrep = findViewById(R.id.btn_home_seg_prep);
        boolean isSec = "sec".equals(homeStageView);
        int white = 0xFFFFFFFF;
        int secColor = ThemeUtil.resolveColor(this, R.attr.thakerTextSecondary, 0xFF475569);
        if (bSec != null) {
            bSec.setBackgroundResource(isSec ? R.drawable.bg_segment_active : 0);
            bSec.setTextColor(isSec ? white : secColor);
        }
        if (bPrep != null) {
            bPrep.setBackgroundResource(!isSec ? R.drawable.bg_segment_active : 0);
            bPrep.setTextColor(!isSec ? white : secColor);
        }
    }

    private void refreshAllDynamicViews() {
        refreshHeaderAndResume();
        populateHomeSections();
        populateSubjectsTab();
        populateLibraryTab();
        populateBookmarks();
        refreshSettingsLabels();
    }

    private void refreshHeaderAndResume() {
        TextView tvGreet = findViewById(R.id.tv_greeting);
        TextView tvStage = findViewById(R.id.tv_stage_badge);
        TextView tvCount = findViewById(R.id.tv_countdown);
        TextView tvStreak = findViewById(R.id.tv_home_streak);
        TextView tvGoal = findViewById(R.id.tv_home_goal_progress);
        ProgressBar pbGoal = findViewById(R.id.pb_home_goal);

        if (tvGreet != null) tvGreet.setText("أهلاً يا " + ThakerStore.getName(this) + "!");
        if (tvStage != null) tvStage.setText("sec".equals(homeStageView) ? "الثالث الثانوي • طريق التميز" : "الصف التاسع الأساسي • أساس التفوق");
        if (tvCount != null) tvCount.setText("متبقي " + ThakerStore.getDaysLeft(this) + " يوماً للامتحان");
        if (tvStreak != null) tvStreak.setText("سلسلتك: " + ThakerStore.getStreak(this) + " يوم");

        int goalTarget = ThakerStore.getDailyGoalTarget(this);
        int goalSolved = ThakerStore.getDailySolvedToday(this);
        if (tvGoal != null) tvGoal.setText("الهدف اليومي: " + goalSolved + " من " + goalTarget + " سؤالاً");
        if (pbGoal != null) pbGoal.setProgress(Math.min(100, Math.round((goalSolved * 100f) / Math.max(1, goalTarget))));

        final String[] res = ThakerStore.getLastResume(this);
        SubjectCatalog.Info info = SubjectCatalog.find(res[0]);
        ImageView ivCover = findViewById(R.id.iv_resume_cover);
        TextView tvSubj = findViewById(R.id.tv_resume_subject);
        TextView tvUnit = findViewById(R.id.tv_resume_unit);
        TextView tvPct = findViewById(R.id.tv_resume_pct);
        ProgressBar pbRes = findViewById(R.id.pb_resume);
        Button btnRes = findViewById(R.id.btn_resume_book);
        final ImageView btnBm = findViewById(R.id.btn_resume_bookmark);

        if (ivCover != null) ivCover.setImageResource(info.coverRes);
        if (tvSubj != null) tvSubj.setText(res[1]);
        if (tvUnit != null) tvUnit.setText(res[2]);
        int pct = 20;
        try { pct = Integer.parseInt(res[5]); } catch (Exception ignored) {}
        if (tvPct != null) tvPct.setText(pct + "%");
        if (pbRes != null) pbRes.setProgress(pct);
        if (btnRes != null) btnRes.setOnClickListener(v -> SubjectCatalog.openTarget(this, res[3], res[4], res[1]));

        if (btnBm != null) {
            boolean saved = ThakerStore.isBookmarkSaved(this, res[4]);
            btnBm.setImageResource(saved ? R.drawable.ic_bookmark_star : R.drawable.ic_bookmark_outline);
            btnBm.setOnClickListener(v -> {
                boolean nowSaved = ThakerStore.toggleBookmark(this, res[1], res[2], res[3], res[4]);
                btnBm.setImageResource(nowSaved ? R.drawable.ic_bookmark_star : R.drawable.ic_bookmark_outline);
                Toast.makeText(this, nowSaved ? "تم الحفظ في المحفوظات" : "أُزيل من المحفوظات", Toast.LENGTH_SHORT).show();
            });
        }
    }

    private void populateHomeSections() {
        LinearLayout sec12 = findViewById(R.id.ll_grade12_section);
        LinearLayout sec9 = findViewById(R.id.ll_grade9_section);
        LinearLayout c12 = findViewById(R.id.ll_grade12_cards);
        LinearLayout c9 = findViewById(R.id.ll_grade9_cards);
        boolean isSec = "sec".equals(homeStageView);

        if (sec12 != null) sec12.setVisibility(isSec ? View.VISIBLE : View.GONE);
        if (sec9 != null) sec9.setVisibility(!isSec ? View.VISIBLE : View.GONE);

        if (c12 != null && isSec) {
            c12.removeAllViews();
            for (SubjectCatalog.Info info : SubjectCatalog.byStage("sec")) {
                c12.addView(buildSubjectCard(info, false));
            }
        }
        if (c9 != null && !isSec) {
            c9.removeAllViews();
            for (SubjectCatalog.Info info : SubjectCatalog.byStage("prep")) {
                c9.addView(buildSubjectCard(info, false));
            }
        }
    }

    private void setupSearchAndFilters() {
        final EditText etSubj = findViewById(R.id.et_search_subjects);
        final View clrSubj = findViewById(R.id.btn_clear_search_subjects);
        if (etSubj != null) {
            etSubj.addTextChangedListener(new TextWatcher() {
                public void beforeTextChanged(CharSequence s, int a, int b, int c) {}
                public void onTextChanged(CharSequence s, int a, int b, int c) {}
                public void afterTextChanged(Editable s) {
                    subjSearchQ = s.toString().trim();
                    if (clrSubj != null) clrSubj.setVisibility(subjSearchQ.isEmpty() ? View.GONE : View.VISIBLE);
                    populateSubjectsTab();
                }
            });
        }
        if (clrSubj != null) clrSubj.setOnClickListener(v -> { if (etSubj != null) etSubj.setText(""); });

        final EditText etLib = findViewById(R.id.et_search_library);
        final View clrLib = findViewById(R.id.btn_clear_search_library);
        if (etLib != null) {
            etLib.addTextChangedListener(new TextWatcher() {
                public void beforeTextChanged(CharSequence s, int a, int b, int c) {}
                public void onTextChanged(CharSequence s, int a, int b, int c) {}
                public void afterTextChanged(Editable s) {
                    libSearchQ = s.toString().trim();
                    if (clrLib != null) clrLib.setVisibility(libSearchQ.isEmpty() ? View.GONE : View.VISIBLE);
                    populateLibraryTab();
                }
            });
        }
        if (clrLib != null) clrLib.setOnClickListener(v -> { if (etLib != null) etLib.setText(""); });

        renderFilterChips(R.id.ll_subjects_filter_chips, true);
        renderFilterChips(R.id.ll_library_filter_chips, false);
    }

    private void renderFilterChips(final int containerId, final boolean isSubjects) {
        LinearLayout ll = findViewById(containerId);
        if (ll == null) return;
        ll.removeAllViews();
        String[][] chips = {
            { "all", "الكل" },
            { "science", "علمية" },
            { "arabic", "لغة عربية" },
            { "islamic", "شرعية" },
            { "prep", "الصف التاسع" }
        };
        String activeKey = isSubjects ? subjFilterCat : libFilterCat;
        float d = getResources().getDisplayMetrics().density;
        for (final String[] ch : chips) {
            boolean act = ch[0].equals(activeKey);
            TextView tv = new TextView(this);
            tv.setText(ch[1]);
            tv.setTextSize(12);
            tv.setTypeface(FontUtil.getKufiBold(this));
            tv.setPadding((int)(14*d), (int)(7*d), (int)(14*d), (int)(7*d));
            tv.setBackgroundResource(act ? R.drawable.bg_segment_active : (ch[0].equals("science") ? R.drawable.pill_blue_soft : R.drawable.pill_gray));
            tv.setTextColor(act ? 0xFFFFFFFF : ThemeUtil.resolveColor(this, R.attr.thakerTextPrimary, 0xFF0F172A));
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.WRAP_CONTENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            lp.setMarginEnd((int)(8*d));
            tv.setLayoutParams(lp);
            tv.setOnClickListener(v -> {
                if (isSubjects) {
                    subjFilterCat = ch[0];
                    renderFilterChips(containerId, true);
                    populateSubjectsTab();
                } else {
                    libFilterCat = ch[0];
                    renderFilterChips(containerId, false);
                    populateLibraryTab();
                }
            });
            ll.addView(tv);
        }
    }

    private void populateSubjectsTab() {
        LinearLayout list = findViewById(R.id.ll_subjects_list);
        if (list == null) return;
        list.removeAllViews();
        int count = 0;
        for (SubjectCatalog.Info info : SubjectCatalog.ALL) {
            if (!"all".equals(subjFilterCat) && !info.category.equals(subjFilterCat)) continue;
            if (!subjSearchQ.isEmpty() && !info.title.contains(subjSearchQ) && !info.subtitle.contains(subjSearchQ)) continue;
            list.addView(buildSubjectCard(info, false));
            count++;
        }
        if (count == 0) addEmptyFilterHint(list, "لا توجد مواد مطابقة للبحث الحالي");
    }

    private void populateLibraryTab() {
        LinearLayout list = findViewById(R.id.ll_library_list);
        if (list == null) return;
        list.removeAllViews();
        int count = 0;
        for (SubjectCatalog.Info info : SubjectCatalog.ALL) {
            if (!"all".equals(libFilterCat) && !info.category.equals(libFilterCat)) continue;
            if (!libSearchQ.isEmpty() && !info.title.contains(libSearchQ) && !info.subtitle.contains(libSearchQ)) continue;
            list.addView(buildSubjectCard(info, true));
            count++;
        }
        if (count == 0) addEmptyFilterHint(list, "لا توجد كتب مطابقة للبحث الحالي");
    }

    private void addEmptyFilterHint(LinearLayout parent, String msg) {
        float d = getResources().getDisplayMetrics().density;
        TextView tv = new TextView(this);
        tv.setText(msg);
        tv.setGravity(Gravity.CENTER);
        tv.setPadding((int)(20*d), (int)(40*d), (int)(20*d), (int)(20*d));
        tv.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextSecondary, 0xFF475569));
        tv.setTypeface(FontUtil.getSansMedium(this));
        parent.addView(tv);
    }

    private View buildSubjectCard(final SubjectCatalog.Info info, final boolean libraryMode) {
        float d = getResources().getDisplayMetrics().density;
        int mastery = ThakerStore.getMastery(this, info.key);

        LinearLayout card = new LinearLayout(this);
        card.setOrientation(LinearLayout.HORIZONTAL);
        card.setGravity(Gravity.CENTER_VERTICAL);
        card.setBackgroundResource(R.drawable.card_surface);
        card.setPadding((int)(12*d), (int)(12*d), (int)(12*d), (int)(12*d));
        card.setElevation(2 * d);
        LinearLayout.LayoutParams clp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        clp.bottomMargin = (int)(10 * d);
        card.setLayoutParams(clp);

        ImageView icon = new ImageView(this);
        icon.setImageResource(libraryMode ? info.coverRes : info.iconRes);
        LinearLayout.LayoutParams ilp = new LinearLayout.LayoutParams((int)((libraryMode ? 62 : 52) * d), (int)((libraryMode ? 82 : 52) * d));
        icon.setLayoutParams(ilp);
        icon.setScaleType(ImageView.ScaleType.FIT_CENTER);
        card.addView(icon);

        LinearLayout mid = new LinearLayout(this);
        mid.setOrientation(LinearLayout.VERTICAL);
        LinearLayout.LayoutParams mlp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
        mlp.setMarginStart((int)(12 * d));
        mlp.setMarginEnd((int)(8 * d));
        mid.setLayoutParams(mlp);

        LinearLayout titleRow = new LinearLayout(this);
        titleRow.setOrientation(LinearLayout.HORIZONTAL);
        titleRow.setGravity(Gravity.CENTER_VERTICAL);

        TextView tvTitle = new TextView(this);
        tvTitle.setText(info.title);
        tvTitle.setTextSize(15);
        tvTitle.setTypeface(FontUtil.getKufiBold(this));
        tvTitle.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextPrimary, 0xFF0F172A));
        titleRow.addView(tvTitle);

        if (info.labFile != null) {
            TextView labTag = new TextView(this);
            labTag.setText("مختبر 3D");
            labTag.setTextSize(10);
            labTag.setTypeface(FontUtil.getKufiBold(this));
            labTag.setBackgroundResource(R.drawable.pill_gold);
            labTag.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerGoldText, 0xFFB45309));
            labTag.setPadding((int)(7*d), (int)(2*d), (int)(7*d), (int)(2*d));
            LinearLayout.LayoutParams tlp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.WRAP_CONTENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            tlp.setMarginStart((int)(7*d));
            labTag.setLayoutParams(tlp);
            titleRow.addView(labTag);
        }
        mid.addView(titleRow);

        TextView tvSub = new TextView(this);
        tvSub.setText(info.subtitle);
        tvSub.setTextSize(12);
        tvSub.setMaxLines(1);
        tvSub.setTypeface(FontUtil.getSansMedium(this));
        tvSub.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextSecondary, 0xFF475569));
        mid.addView(tvSub);

        LinearLayout progRow = new LinearLayout(this);
        progRow.setOrientation(LinearLayout.HORIZONTAL);
        progRow.setGravity(Gravity.CENTER_VERTICAL);
        LinearLayout.LayoutParams prlp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        prlp.topMargin = (int)(6 * d);
        progRow.setLayoutParams(prlp);

        ProgressBar pb = new ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal);
        pb.setMax(100);
        pb.setProgress(mastery);
        pb.setProgressDrawable(getResources().getDrawable(R.drawable.progress_mini_emerald, getTheme()));
        pb.setLayoutParams(new LinearLayout.LayoutParams(0, (int)(5 * d), 1f));
        progRow.addView(pb);

        TextView tvPct = new TextView(this);
        tvPct.setText(mastery + "%");
        tvPct.setTextSize(11);
        tvPct.setTypeface(FontUtil.getKufiBold(this));
        tvPct.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerPrimary, 0xFF059669));
        LinearLayout.LayoutParams plp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.WRAP_CONTENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        plp.setMarginStart((int)(8 * d));
        tvPct.setLayoutParams(plp);
        progRow.addView(tvPct);
        mid.addView(progRow);

        card.addView(mid);

        ImageView chev = new ImageView(this);
        chev.setImageResource(libraryMode ? R.drawable.ic_book_open : R.drawable.ic_chevron_left);
        chev.setColorFilter(ThemeUtil.resolveColor(this, libraryMode ? R.attr.thakerPrimary : R.attr.thakerTextMuted, 0xFF059669));
        chev.setLayoutParams(new LinearLayout.LayoutParams((int)(20 * d), (int)(20 * d)));
        card.addView(chev);

        card.setOnClickListener(v -> {
            if (libraryMode) {
                SubjectCatalog.openTarget(this, info.isPdf() ? "pdf" : "html", info.bookTarget, info.title);
            } else {
                Intent i = new Intent(this, SubjectActivity.class);
                i.putExtra("subject_key", info.key);
                startActivity(i);
            }
        });
        return card;
    }

    private void populateBookmarks() {
        LinearLayout list = findViewById(R.id.ll_bookmarks_list);
        View empty = findViewById(R.id.ll_bookmarks_empty);
        TextView tvCount = findViewById(R.id.tv_bookmarks_count);
        if (list == null) return;
        list.removeAllViews();

        JSONArray arr = ThakerStore.getBookmarks(this);
        if (tvCount != null) tvCount.setText("عدد العناصر المحفوظة: " + arr.length());
        if (empty != null) empty.setVisibility(arr.length() == 0 ? View.VISIBLE : View.GONE);

        float d = getResources().getDisplayMetrics().density;
        for (int i = arr.length() - 1; i >= 0; i--) {
            final int idx = i;
            JSONObject bm = arr.optJSONObject(i);
            if (bm == null) continue;
            final String title = bm.optString("title", "درس محفوظ");
            final String sub = bm.optString("subtitle", "");
            final String type = bm.optString("type", "html");
            final String target = bm.optString("target", "chemistry-12th-book.html");

            LinearLayout row = new LinearLayout(this);
            row.setOrientation(LinearLayout.HORIZONTAL);
            row.setGravity(Gravity.CENTER_VERTICAL);
            row.setBackgroundResource(R.drawable.card_surface);
            row.setPadding((int)(14*d), (int)(12*d), (int)(14*d), (int)(12*d));
            LinearLayout.LayoutParams rlp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            rlp.bottomMargin = (int)(10 * d);
            row.setLayoutParams(rlp);

            ImageView star = new ImageView(this);
            star.setImageResource(R.drawable.ic_bookmark_star);
            star.setColorFilter(0xFFF59E0B);
            star.setLayoutParams(new LinearLayout.LayoutParams((int)(24*d), (int)(24*d)));
            row.addView(star);

            LinearLayout txt = new LinearLayout(this);
            txt.setOrientation(LinearLayout.VERTICAL);
            LinearLayout.LayoutParams tlp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
            tlp.setMarginStart((int)(12*d));
            txt.setLayoutParams(tlp);

            TextView t1 = new TextView(this);
            t1.setText(title);
            t1.setTextSize(15);
            t1.setTypeface(FontUtil.getKufiBold(this));
            t1.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextPrimary, 0xFF0F172A));
            txt.addView(t1);

            if (!sub.isEmpty()) {
                TextView t2 = new TextView(this);
                t2.setText(sub);
                t2.setTextSize(12);
                t2.setTypeface(FontUtil.getSansMedium(this));
                t2.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextSecondary, 0xFF475569));
                txt.addView(t2);
            }
            row.addView(txt);

            ImageView del = new ImageView(this);
            del.setImageResource(R.drawable.ic_trash);
            del.setColorFilter(ThemeUtil.resolveColor(this, R.attr.thakerRoseText, 0xFFBE123C));
            del.setPadding((int)(8*d), (int)(8*d), (int)(8*d), (int)(8*d));
            del.setLayoutParams(new LinearLayout.LayoutParams((int)(34*d), (int)(34*d)));
            del.setOnClickListener(v -> {
                ThakerStore.removeBookmark(this, idx);
                populateBookmarks();
                refreshHeaderAndResume();
            });
            row.addView(del);

            row.setOnClickListener(v -> SubjectCatalog.openTarget(this, type, target, title));
            list.addView(row);
        }
    }

    private void setupSettingsView() {
        Switch swDark = findViewById(R.id.switch_dark);
        if (swDark != null) {
            swDark.setChecked(ThakerStore.isDark(this));
            swDark.setOnCheckedChangeListener((b, isChecked) -> {
                ThakerStore.setDark(this, isChecked);
                recreate();
            });
        }

        View btnEditName = findViewById(R.id.btn_edit_profile);
        if (btnEditName != null) btnEditName.setOnClickListener(v -> {
            final EditText input = new EditText(this);
            input.setText(ThakerStore.getName(this));
            new AlertDialog.Builder(this)
                .setTitle("تعديل اسم الطالب")
                .setView(input)
                .setPositiveButton("حفظ", (d, w) -> {
                    ThakerStore.saveProfile(this, input.getText().toString(), ThakerStore.getStage(this), ThakerStore.getDaysLeft(this));
                    refreshHeaderAndResume();
                    refreshSettingsLabels();
                })
                .setNegativeButton("إلغاء", null)
                .show();
        });

        View btnStage = findViewById(R.id.btn_stage_settings);
        if (btnStage != null) btnStage.setOnClickListener(v -> {
            String next = "sec".equals(homeStageView) ? "prep" : "sec";
            homeStageView = next;
            ThakerStore.setStage(this, next);
            styleStageSwitcher();
            populateHomeSections();
            refreshHeaderAndResume();
            refreshSettingsLabels();
            Toast.makeText(this, "sec".equals(next) ? "تم التحويل إلى الثالث الثانوي" : "تم التحويل إلى الصف التاسع", Toast.LENGTH_SHORT).show();
        });

        View btnDays = findViewById(R.id.btn_edit_days);
        if (btnDays != null) btnDays.setOnClickListener(v -> showNumberEditDialog("تعديل عدد الأيام المتبقية للامتحان", ThakerStore.getDaysLeft(this), val -> {
            ThakerStore.setDaysLeft(this, val);
            refreshHeaderAndResume();
            refreshSettingsLabels();
        }));

        View btnGoal = findViewById(R.id.btn_edit_goal);
        if (btnGoal != null) btnGoal.setOnClickListener(v -> showNumberEditDialog("تحديد الهدف اليومي للأسئلة", ThakerStore.getDailyGoalTarget(this), val -> {
            ThakerStore.setDailyGoalTarget(this, val);
            refreshHeaderAndResume();
            refreshSettingsLabels();
        }));

        View btnProg = findViewById(R.id.btn_view_progress_settings);
        if (btnProg != null) btnProg.setOnClickListener(v -> startActivity(new Intent(this, ProgressActivity.class)));

        View btnAbout = findViewById(R.id.btn_about_thaker);
        if (btnAbout != null) btnAbout.setOnClickListener(v -> new AlertDialog.Builder(this)
            .setTitle("منصة ذاكر التعليمية التفاعلية")
            .setMessage("الإصدار الاحترافي V3.5\n• 14 كتاباً دراسياً للثالث الثانوي والتاسع\n• 4 مختبرات علمية وهندسية ثلاثية الأبعاد\n• ملخصات ذكية، بنك أخطاء وتتبع تقدم\n• يعمل 100% بدون الحاجة إلى إنترنت.")
            .setPositiveButton("حسناً", null)
            .show());

        View btnReset = findViewById(R.id.btn_reset_progress);
        if (btnReset != null) btnReset.setOnClickListener(v -> new AlertDialog.Builder(this)
            .setTitle("إعادة ضبط الإحصائيات")
            .setMessage("هل تريد مسح سجل الاختبارات ونسب الإتقان والمحفوظات والبدء من جديد؟")
            .setPositiveButton("نعم، إعادة الضبط", (d, w) -> {
                ThakerStore.resetProgressOnly(this);
                refreshAllDynamicViews();
                Toast.makeText(this, "تمت إعادة الضبط", Toast.LENGTH_SHORT).show();
            })
            .setNegativeButton("تراجع", null)
            .show());
    }

    private interface IntCallback { void onValue(int val); }

    private void showNumberEditDialog(String title, int initial, IntCallback cb) {
        final EditText et = new EditText(this);
        et.setInputType(android.text.InputType.TYPE_CLASS_NUMBER);
        et.setText(String.valueOf(initial));
        new AlertDialog.Builder(this)
            .setTitle(title)
            .setView(et)
            .setPositiveButton("تأكيد", (d, w) -> {
                try {
                    cb.onValue(Integer.parseInt(et.getText().toString().trim()));
                } catch (Exception ignored) {}
            })
            .setNegativeButton("إلغاء", null)
            .show();
    }

    private void refreshSettingsLabels() {
        TextView tvName = findViewById(R.id.tv_settings_name);
        TextView tvStage = findViewById(R.id.tv_settings_stage);
        TextView tvDays = findViewById(R.id.tv_setting_days);
        TextView tvGoal = findViewById(R.id.tv_setting_goal);
        if (tvName != null) tvName.setText(ThakerStore.getName(this));
        if (tvStage != null) tvStage.setText("المرحلة: " + ("sec".equals(homeStageView) ? "الثالث الثانوي" : "الصف التاسع الأساسي"));
        if (tvDays != null) tvDays.setText("المتبقي: " + ThakerStore.getDaysLeft(this) + " يوماً");
        if (tvGoal != null) tvGoal.setText(ThakerStore.getDailyGoalTarget(this) + " سؤالاً يومياً");
    }
}
