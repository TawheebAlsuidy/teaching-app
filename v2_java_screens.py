#!/usr/bin/env python3
"""
V2/V3 Flagship Android Activity Screens Generator for Thaker (ذاكر).
Emits SubjectCatalog (12 Grade-12 + 4 Grade-9 books, summaries & question banks),
MainActivity, SubjectActivity, ProgressActivity, SummaryActivity, and QuizActivity.
"""
import os


def _w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")


def write_v2_screens_java(base_dir):
    pkg = f"{base_dir}/src/com/thaker/app"

    # =========================================================================
    # 1. SubjectCatalog.java — Single Authoritative Metadata, Summaries & Quizzes
    # =========================================================================
    _w(f"{pkg}/SubjectCatalog.java", '''package com.thaker.app;

import android.content.Context;
import android.content.Intent;
import org.json.JSONArray;
import org.json.JSONObject;
import java.util.ArrayList;
import java.util.List;

public class SubjectCatalog {
    public static class Info {
        public final String key;
        public final String title;
        public final String subtitle;
        public final String stage;    // "sec" or "prep"
        public final String category; // "science", "arabic", "islamic", "prep"
        public final int coverRes;
        public final int iconRes;
        public final String bookTarget; // filename.html or "pdf:sci_p1"
        public final String labFile;    // nullable

        public Info(String key, String title, String subtitle, String stage, String category,
                    int coverRes, int iconRes, String bookTarget, String labFile) {
            this.key = key;
            this.title = title;
            this.subtitle = subtitle;
            this.stage = stage;
            this.category = category;
            this.coverRes = coverRes;
            this.iconRes = iconRes;
            this.bookTarget = bookTarget;
            this.labFile = labFile;
        }

        public boolean isPdf() {
            return bookTarget != null && bookTarget.startsWith("pdf:");
        }
    }

    public static final Info[] ALL = {
        // Grade 12 Scientific & Interactive
        new Info("chem_12", "الكيمياء", "الكيمياء الكهربائية، الحرارية والعضوية", "sec", "science",
            R.drawable.ic_cover_chem, R.drawable.ic_subj_chem, "chemistry-12th-book.html", "chem-lab-book.html"),
        new Info("physics", "الفيزياء", "الميكانيكا، الكهرباء المترددة والفيزياء الحديثة", "sec", "science",
            R.drawable.ic_cover_physics, R.drawable.ic_subj_physics, "physics-12th-book.html", "physics-12th-lab.html"),
        new Info("bio", "الأحياء", "التكوين الجنيني، الوراثة، الأيض والتقانة", "sec", "science",
            R.drawable.ic_cover_bio, R.drawable.ic_subj_bio, "biology-12th-book.html", "biology-12th-lab.html"),
        new Info("math12", "الرياضيات", "التفاضل، التكامل، الأعداد المركبة والقطوع", "sec", "science",
            R.drawable.ic_cover_math12, R.drawable.ic_subj_math12, "math-12th-book.html", "math-12th-lab.html"),

        // Grade 12 Arabic Language
        new Info("lit", "الأدب والنصوص", "تطور الشعر والنثر، المدارس الأدبية والنقد", "sec", "arabic",
            R.drawable.ic_cover_literature, R.drawable.ic_subj_literature, "arabic-literature-12th-book.html", null),
        new Info("reading", "القراءة", "النصوص القرائية، القيم الفكرية والتحليل اللغوي", "sec", "arabic",
            R.drawable.ic_cover_reading, R.drawable.ic_subj_reading, "arabic-reading-12th-book.html", null),
        new Info("grammar", "النحو والصرف", "التوابع، الأساليب النحوية وأبنية الصرف", "sec", "arabic",
            R.drawable.ic_cover_grammar, R.drawable.ic_subj_grammar, "arabic-grammar-12th-book.html", null),

        // Grade 12 Islamic Studies
        new Info("quran", "القرآن الكريم", "التجويد، التفسير الموضوعي وعلوم القرآن", "sec", "islamic",
            R.drawable.ic_cover_quran, R.drawable.ic_subj_quran, "quran-12th-book.html", null),
        new Info("iman", "الإيمان", "أصول العقيدة، التوحيد والقيم الإيمانية", "sec", "islamic",
            R.drawable.ic_cover_iman, R.drawable.ic_subj_iman, "iman-12th-book.html", null),
        new Info("hadith", "الحديث الشريف", "الأحاديث النبوية، مصطلح الحديث والأخلاق", "sec", "islamic",
            R.drawable.ic_cover_hadith, R.drawable.ic_subj_hadith, "hadith-12th-book.html", null),
        new Info("fikh", "الفقه الإسلامي", "المعاملات، الأحوال الشخصية والأحكام الفقهية", "sec", "islamic",
            R.drawable.ic_cover_fikh, R.drawable.ic_subj_fikh, "fikh-12th-book.html", null),
        new Info("sirah", "السيرة النبوية", "الدعوة، الغزوات وبناء المجتمع النبوي", "sec", "islamic",
            R.drawable.ic_cover_sirah, R.drawable.ic_subj_sirah, "sirah-12th-book.html", null),

        // Grade 9 Preparatory PDFs
        new Info("sci_p1", "العلوم (الجزء الأول)", "الصف التاسع • المادة، الكيمياء والحركة", "prep", "prep",
            R.drawable.ic_cover_science, R.drawable.ic_subj_science, "pdf:sci_p1", null),
        new Info("sci_p2", "العلوم (الجزء الثاني)", "الصف التاسع • الكهرباء، الوراثة والبيئة", "prep", "prep",
            R.drawable.ic_cover_science, R.drawable.ic_subj_science, "pdf:sci_p2", null),
        new Info("math_p1", "الرياضيات (الجزء الأول)", "الصف التاسع • الجبر، التحليل والمعادلات", "prep", "prep",
            R.drawable.ic_cover_math, R.drawable.ic_subj_math, "pdf:math_p1", null),
        new Info("math_p2", "الرياضيات (الجزء الثاني)", "الصف التاسع • الهندسة المستوية والمثلثات", "prep", "prep",
            R.drawable.ic_cover_math, R.drawable.ic_subj_math, "pdf:math_p2", null),
    };

    public static Info find(String key) {
        if (key != null) {
            for (Info info : ALL) {
                if (info.key.equals(key)) return info;
            }
        }
        return ALL[0];
    }

    public static List<Info> byStage(String stage) {
        List<Info> list = new ArrayList<>();
        for (Info info : ALL) {
            if (stage == null || "all".equals(stage) || info.stage.equals(stage)) {
                list.add(info);
            }
        }
        return list;
    }

    public static String[] allSecKeys() {
        return new String[] {
            "chem_12", "physics", "bio", "math12",
            "lit", "reading", "grammar",
            "quran", "iman", "hadith", "fikh", "sirah"
        };
    }

    public static String[] allPrepKeys() {
        return new String[] { "sci_p1", "sci_p2", "math_p1", "math_p2" };
    }

    public static void openTarget(Context c, String openType, String target, String title) {
        if ("pdf".equals(openType) || (target != null && target.startsWith("pdf:"))) {
            String key = target != null && target.startsWith("pdf:") ? target.substring(4) : target;
            Intent i = new Intent(c, BookViewerActivity.class);
            i.putExtra("book_key", key);
            i.putExtra("unit_num", 1);
            c.startActivity(i);
        } else {
            Intent i = new Intent(c, LabActivity.class);
            i.putExtra("asset_file", target);
            if (title != null) i.putExtra("title", title);
            c.startActivity(i);
        }
    }

    public static String[] getUnits(String key) {
        switch (key) {
            case "chem_12": return new String[] { "العناصر الانتقالية", "الكيمياء الحرارية", "الكيمياء الكهربائية", "الحركية الكيميائية", "الكيمياء العضوية", "الكيمياء النووية" };
            case "physics": return new String[] { "كمية التحرك والمقذوفات", "التيار المتردد", "الإلكترونيات", "الفيزياء الذرية والأطياف", "الفيزياء النووية" };
            case "bio": return new String[] { "الدعامة والتنسيق العصبي", "التكاثر والتكوين الجنيني", "الوراثة والجينات", "التقانة الحيوية" };
            case "math12": return new String[] { "الأعداد المركبة", "مبدأ العد والتوافيق", "القطوع المخروطية", "النهايات والاشتقاق", "التكامل وتطبيقاته" };
            case "lit": return new String[] { "الشعر العربي الحديث", "المدارس الأدبية", "المقالة والقصة والمسرحية", "النقد الأدبي والذوق" };
            case "reading": return new String[] { "الفكر العلمي والحضاري", "قضايا الشباب والمجتمع", "اللغة العربية وتحديات العصر", "التنمية والإبداع" };
            case "grammar": return new String[] { "التوابع (النعت والتوكيد)", "أسلوب التعجب والمدح والذم", "النداء والاستثناء", "المصادر والمشتقات والإعلال" };
            case "quran": return new String[] { "أحكام التجويد والمدود", "التفسير الموضوعي للآيات", "علوم القرآن الكريم", "القيم الأخلاقية والاجتماعية" };
            case "iman": return new String[] { "حقيقة الإيمان وتجديده", "توحيد الألوهية والربوبية", "الإيمان باليوم الآخر والقدر", "أثر العقيدة في بناء السلوك" };
            case "hadith": return new String[] { "مصطلح الحديث والرواية", "أحاديث إصلاح القلب والنية", "أحاديث التكافل الاجتماعي", "آداب المسلم وحقوق الأخوة" };
            case "fikh": return new String[] { "فقه المعاملات المالية المعاصرة", "البيوع والربا وأحكامها", "فقه الأسرة والأحوال الشخصية", "مقاصد الشريعة والقضاء" };
            case "sirah": return new String[] { "العهد المكي وبناء العقيدة", "الهجرة وتأسيس الدولة المدنية", "الغزوات الكبرى والدروس العسكرية", "حجة الوداع ووفاة النبي ﷺ" };
            case "sci_p1": return new String[] { "المحاليل والأحماض والقواعد", "التفاعلات الكيميائية", "القوة والحركة", "الضغط والموائع" };
            case "sci_p2": return new String[] { "الكهرباء والمغناطيسية", "الوراثة والتكيف", "الكائنات والبيئة", "الأرض والغلاف الجوي" };
            case "math_p1": return new String[] { "المجموعات والعلاقات", "تحليل المقادير الجبرية", "المعادلات والمتراجحات", "الكسور الجبرية" };
            default: return new String[] { "الدائرة وزواياها", "التشابه والمثلثات القائمة", "النسب المثلثية", "الإحصاء والاحتمالات" };
        }
    }

    public static String[][] getSummaryCards(String key) {
        switch (key) {
            case "chem_12":
                return new String[][] {
                    { "الخلية الجلفانية وفرق الجهد", "E°cell = E°cathode - E°anode | يحدث الأكسدة عند الأنود والاختزال عند الكاثود وتنتقل الإلكترونات من الأنود للكاثود." },
                    { "قوانين فاراداي للتحليل الكهربائي", "كمية الكهرباء Q = I × t (كولوم). الفاراداي الواحد 96500 كولوم يرسب مكافئاً غرامياً واحداً من المادة." },
                    { "سرعة التفاعل والاتزان", "يزيد ارتفاع الحرارة والتركيز والسطح المعرض والعامل الحفاز من سرعة التفاعل دون تغيير موضع الاتزان." },
                    { "الهيدروكربونات والمجموعات الوظيفية", "الألكانات CnH2n+2 مشبعة، الألكينات CnH2n رابطة مزدوجة، والكحولات تحتوي مجموعة الهيدروكسيل -OH." }
                };
            case "physics":
                return new String[][] {
                    { "كمية التحرك الخطي والدفع", "P = m × v وتقاس بـ (كجم.م/ث). الدفع I = F × Δt = ΔP ويُحفظ الزخم في التصادمات المعزولة." },
                    { "دوائر التيار المتردد R-L-C", "المعاوقة الكلية Z = √(R² + (XL - XC)²) وتتحقق حالة الرنين عندما XL = XC وعندها تصبح الزاوية صفراً." },
                    { "الظاهرة الكهروضوئية", "طاقة الفوتون E = h × f. تنطلق الإلكترونات إذا كان تردد الضوء الساقط أكبر من التردد الحرج للمعدن." },
                    { "طاقة الربط النووية", "ΔE = Δm × 931.5 MeV، وتفسر استقرار النوى الثقيلة والخفيفة عبر التفاعلات النووية والانشطار." }
                };
            case "bio":
                return new String[][] {
                    { "السيال العصبي والتشابك", "يبلغ جهد الراحة قرابة -70mV، وينتقل التنبيه عبر القنوات الأيونية والناقلات الكيميائية في الشق التشابكي." },
                    { "وراثة مندل والجينات", "قانون الانعزال والتوزيع الحر، وتُحمل صفات مثل عمى الألوان على الكروموسوم الجنسي X." },
                    { "تخليق البروتين", "تُنسخ الشيفرة من DNA إلى mRNA في النواة، ثم تُترجم في الريبوسومات بواسطة tRNA لبناء سلسلة الببتيد." }
                };
            case "math12":
                return new String[][] {
                    { "الأعداد المركبة ونظرية ديموافر", "z = r(cos θ + i sin θ) حيث r = √(x²+y²)، و zⁿ = rⁿ(cos nθ + i sin nθ) لتحليل القوى والجذور." },
                    { "المشتقات والتكامل", "التكامل عكس التفاضل: ∫xⁿ dx = xⁿ⁺¹/(n+1) + C، ويُستخدم لحساب المساحات المحصورة والحجوم الدورانية." },
                    { "القطوع المخروطية", "القطع المكافئ (e=1)، القطع الناقص (e<1: x²/a² + y²/b² = 1)، والقطع الزائد (e>1)." }
                };
            case "lit":
                return new String[][] {
                    { "المدرسة الكلاسيكية والإحياء", "أعادت للشعر العربي رصانته وبناءه الخليلي مع معالجة قضايا الأمة والنهضة مثل شوقي وحافظ." },
                    { "التجديد والشعر الحر", "تحرر من القافية الموحدة واعتمد التفعيلة الواحدة والرمز للتعبير عن التجربة الإنسانية الحديثة." },
                    { "القصة والمسرحية النثرية", "تقوم القصة على الحدث والشخصيات والزمان والمكان والعقدة والحل بلغة سردية مكثفة." }
                };
            case "reading":
                return new String[][] {
                    { "مهارات الاستيعاب والتحليل", "استخلاص الفكرة الرئيسة والأفكار الجزئية، التمييز بين الحقيقة والرأي، وفهم الدلالات السياقية." },
                    { "اللغة والتفكير العلمي", "يعتمد النص العلمي على الدقة الموضوعية والاستدلال المنطقي بعيداً عن المبالغة اللفظية." }
                };
            case "grammar":
                return new String[][] {
                    { "الاستثناء وأركانه", "المستثنى بـ(إلا) يُنصب وجوباً في التام المثبت، ويجوز النصب أو البدل في التام المنفي، ويعرب حسب موقعه في الناقص المنفي." },
                    { "أساليب المدح والذم والتعجب", "للتعجب صيغتان قياسيتان: ما أفعله وأفعل به، وللمدح (نِعم/حبذا) وللذم (بئس/لا حبذا)." },
                    { "الإعلال والإبدال", "تغييرات صرفية تطرأ على حروف العلة أو الصوامت طلباً للخفة والانسجام الصوتي في الكلمة العربية." }
                };
            case "quran":
                return new String[][] {
                    { "أحكام المدود", "المد اللازم الكلمي والحرفي يُمد ست حركات لزوماً، والمد المتصل 4-5 حركات وجوباً لاتصاله بالهمز." },
                    { "التفسير الموضوعي", "جمع الآيات ذات الموضوع القرآني الواحد ودراسة سياقها ومقاصدها التشريعية والتربوية." }
                };
            case "iman":
                return new String[][] {
                    { "التوحيد الخالص ومقتضياته", "إفراد الله تعالى بالربوبية والألوهية والأسماء والصفات هو أساس صلاح الفرد والمجتمع." },
                    { "الإيمان والعمل الصالح", "الإيمان قول باللسان واعتقاد بالجنان وعمل بالأركان، يزيد بالطاعة وينقص بالمعصية." },
                    { "اليوم الآخر وأثره التربوي", "استحضار الحساب والجزاء يورث الاستقامة والأمانة ويحرر الإنسان من الظلم واليأس." }
                };
            case "hadith":
                return new String[][] {
                    { "ضوابط الحديث الصحيح", "ما اتصل سنده بنقل العدل الضابط عن مثله إلى منتهاه من غير شذوذ ولا علة قادحة." },
                    { "حديث النية والإخلاص", "«إنما الأعمال بالنيات» ميزان الأعمال الباطنية؛ به تتفاوت الدرجات وتُقبل الطاعات." },
                    { "التكافل وحق المسلم", "المؤمن للمؤمن كالبنيان يشد بعضه بعضاً؛ قوامه الرحمة، التناصح، ونبذ الحسد والقطيعة." }
                };
            case "fikh":
                return new String[][] {
                    { "أحكام البيوع والمعاملات", "يشترط لصحة البيع الرضا، إباحة المبيع، ملك البائع له، والقدرة على تسليمه والبعد عن الغرر والربا." },
                    { "الربا وأنواعه", "ربا الفضل وربا النسيئة محرمان بالنصوص القطعية لما يسببانه من ظلم اقتصادي وتكديس الثروة." },
                    { "مقاصد الشريعة الخمسة", "حفظ الدين، والنفس، والعقل، والنسل، والمال هي الكليات التي جاءت التشريعات لحمايتها." }
                };
            case "sirah":
                return new String[][] {
                    { "دروس الهجرة النبوية", "تجلت في التخطيط الدقيق والأخذ بالأسباب مع صدق التوكل على الله وبناء المؤاخاة في المدينة." },
                    { "وثيقة المدينة", "أرست أسس المواطنة والعدل والتعايش والدفاع المشترك بين جميع مكونات المجتمع المدني." },
                    { "صلح الحديبية والفتح المبين", "كان الصلح فتحاً دبلوماسياً مهّد لانتشار الإسلام ودخول الناس فيه أفواجاً." }
                };
            default:
                return new String[][] {
                    { "ملخص الأساسيات المركزة", "راجع التعريفات والرموز، درّب يدك على المسائل المحلولة، واختبر حفظك بانتظام." },
                    { "استراتيجية الحل في الامتحان", "اقرأ المعطيات بعناية، وحّد الوحدات قبل التعويض، وتحقق من منطقية النتيجة النهائية." }
                };
        }
    }

    public static JSONArray getQuestions(String key) {
        JSONArray arr = new JSONArray();
        String[][] bank = getRawQuestions(key);
        for (String[] item : bank) {
            try {
                JSONObject o = new JSONObject();
                o.put("q", item[0]);
                JSONArray opts = new JSONArray();
                opts.put(item[1]);
                opts.put(item[2]);
                opts.put(item[3]);
                opts.put(item[4]);
                o.put("opts", opts);
                o.put("ans", Integer.parseInt(item[5]));
                o.put("exp", item[6]);
                arr.put(o);
            } catch (Exception ignored) {}
        }
        return arr;
    }

    private static String[][] getRawQuestions(String key) {
        switch (key) {
            case "chem_12":
                return new String[][] {
                    {"في الخلية الجلفانية، عند أي قطب تحدث عملية الأكسدة؟", "الأنود (المصعد)", "الكاثود (المهبط)", "القنطرة الملحية", "الإلكتروليت", "0", "تحدث الأكسدة (فقد الإلكترونات) دائماً عند الأنود، والاختزال عند الكاثود."},
                    {"ما وحدة قياس كمية الكهرباء في النظام الدولي؟", "الأمبير", "الفولت", "الكولوم", "الأوم", "2", "كمية الكهرباء Q = I × t وتُقاس بالكولوم."},
                    {"أي من الآتي صيغة الألكينات العامة؟", "CnH2n+2", "CnH2n", "CnH2n-2", "CnH2n+1OH", "1", "الألكينات تحتوي على رابطة مزدوجة واحدة وصيغتها العامة CnH2n."}
                };
            case "physics":
                return new String[][] {
                    {"في دائرة رنين كهربائي متردد، متى تكون شدة التيار أكبر ما يمكن؟", "عندما تكون XL > XC", "عندما تكون XL = XC", "عندما تكون R = 0 فقط", "عندما ينعدم التردد", "1", "في الرنين تتساوى الممانعة الحثية والسعوية XL = XC فتصبح المعاوقة Z = R وهي أقل قيمة."},
                    {"ما وحدة قياس كمية التحرك الخطي؟", "نيوتن.ث", "جول/ث", "واط.م", "كجم/م²", "0", "الدفع = التغير في كمية التحرك، ووحدته نيوتن.ث أو كجم.م/ث."},
                    {"تفسر الظاهرة الكهروضوئية طبيعة الضوء:", "الموجية فقط", "الجسيمية (الفوتونات)", "الكهربائية الساكنة", "المغناطيسية", "1", "أثبت أينشتاين أن الضوء يتكون من كمات طاقة (فوتونات) E = hf."}
                };
            case "bio":
                return new String[][] {
                    {"ما العضية الخلوية المسؤولة عن ترجمة الشيفرة الوراثية وبناء البروتين؟", "الميتوكوندريا", "الريبوسوم", "أجسام جولجي", "الليسوسوم", "1", "الريبوسومات هي مصنع تخليق البروتين بربط الأحماض الأمينية وفق تسلسل mRNA."},
                    {"كم يبلغ جهد الراحة في الخلية العصبية تقريباً؟", "+35 ملي فولت", "0 ملي فولت", "-70 ملي فولت", "-120 ملي فولت", "2", "في حالة الراحة يكون السطح الداخلي للغشاء سالباً بحوالي -70mV."}
                };
            case "math12":
                return new String[][] {
                    {"ما قيمة i² في مجموعة الأعداد المركبة؟", "1", "-1", "i", "0", "1", "العدد التخيلي i معرف بحيث i = √(-1) وبالتالي i² = -1."},
                    {"ما الاختلاف المركزي للقطع المكافئ؟", "أصغر من 1", "يساوي 1", "أكبر من 1", "يساوي صفر", "1", "القطع المكافئ اختلافه المركزي e = 1 دائماً."}
                };
            case "quran":
                return new String[][] {
                    {"كم حركة يُمد المد اللازم اتفاقاً بين القراء؟", "حركتان", "أربع حركات", "ست حركات", "ثلاث حركات", "2", "المد اللازم يمد ست حركات لزوماً لسكون ما بعد حرف المد."},
                    {"نوع المد في كلمة (السماء) هو مد:", "منفصل جائز", "متصل واجب", "عارض للسكون", "بدل", "1", "اجتمع حرف المد والهمزة في كلمة واحدة فهو مد متصل واجب."}
                };
            case "iman":
                return new String[][] {
                    {"أي من الآتي يمثل توحيد الألوهية؟", "إفراد الله بالخلق والرزق", "إفراد الله بالعبادة والطاعة", "إثبات الأسماء الحسنى", "تدبر الكون فقط", "1", "توحيد الألوهية هو إفراد الله وحده بجميع أنواع العبادة كالدعاء والرجاء والتوكل."},
                    {"أثر الإيمان باليوم الآخر على سلوك المؤمن أنه يثمر:", "الاستقامة والأمانة ومراقبة الله", "التكاسل عن العمل", "اليأس من التوبة", "الانغماس في الدنيا", "0", "يقين المؤمن بالبعث والحساب يدفعه للإحسان وضبط السلوك في السر والعلن."}
                };
            case "hadith":
                return new String[][] {
                    {"من شروط الحديث الصحيح التي تضمن عدم شذوذه:", "كثرة الرواة في كل طبقة فقط", "اتصال السند وعدالة الرواة وضبطهم مع السلامة من الشذوذ والعلة", "أن يروى في كتب التاريخ فقط", "أن يكون موقوفاً", "1", "الحديث الصحيح يجمع خمسة شروط: اتصال السند، عدالة الرواة، الضبط التام، انتفاء الشذوذ، وانتفاء العلة."},
                    {"الحديث الجامع «إنما الأعمال بالنيات» يركز على أصل:", "السرعة في الأداء", "الإخلاص ومتابعة النية", "الكثرة العددية", "الاجتهاد اللغوي", "1", "النية الصالحة المخلصة لله هي شرط قبول كل عمل وسبب بركته."}
                };
            case "fikh":
                return new String[][] {
                    {"أين يقع تحريم الربا في الفقه الإسلامي؟", "مكروه تنزيهاً", "مباح للحاجة", "من كبائر المحرمات القطعية", "خلاف فيه يسير", "2", "الربا محرم بالقرآن والسنة والإجماع لما فيه من أكل أموال الناس بالباطل."},
                    {"من المقاصد الكلية الخمسة للشريعة:", "حفظ الدين والنفس والعقل والنسل والمال", "حفظ اللغة والشعر", "حفظ العادات المحلية", "حفظ السفر والترحال", "0", "أجمع العلماء على أن الضرورات الخمس هي الدين والنفس والعقل والنسل والمال."}
                };
            case "sirah":
                return new String[][] {
                    {"أول عمل أساسي قام به النبي ﷺ عند وصوله المدينة لبناء الأمة:", "إنشاء الأسواق الخارجية", "بناء المسجد والمؤاخاة وكتابة الوثيقة", "توجيه السرايا البعيدة فقط", "عزل المهاجرين", "1", "بدأ ﷺ ببناء المسجد جامعاً ومركزاً للأمة، والمؤاخاة، ووثيقة المدينة لتنظيم الحقوق."},
                    {"ما الوصف القرآني لصلح الحديبية؟", "النصر الأخير", "فتحاً مبيناً", "هدنة مؤقتة", "اختباراً عسيراً", "1", "نزل قوله تعالى: «إنا فتحنا لك فتحاً مبيناً» تعبيراً عن عظيم أثر صلح الحديبية."}
                };
            case "lit":
                return new String[][] {
                    {"من أبرز شعراء مدرسة الإحياء والكلاسيكية:", "أحمد شوقي وحافظ إبراهيم", "بدر شاكر السياب", "نزار قباني", "أدونيس", "0", "أحمد شوقي وحافظ إبراهيم من أعلام مدرسة الإحياء والبعث."},
                    {"ما المقصود بالشعر الحر (التفعيلة)؟", "الاعتماد على تفعيلة واحدة دون التزام بعدد ثابت في السطر", "إلغاء الوزن والموسيقى تماماً", "كتابة النثر المسجوع", "الالتزام بالقافية الموحدة", "0", "الشعر الحر يقوم على وحدة التفعيلة مع التنوع في طول الأسطر وتجديد القوافي."}
                };
            case "grammar":
                return new String[][] {
                    {"في جملة: (حضر الطلابُ إلا طالباً)، ما إعراب (طالباً)؟", "فاعل مرفوع", "مستثنى منصوب وجوباً", "بدل مرفوع", "خبر منصوب", "1", "الكلام تام مثبت، فيجب نصب المستثنى بإلا."},
                    {"ما صيغتا التعجب القياسيتان؟", "ما أفعله وأفعل به", "فعل ويفعل", "نعم وبئس", "يا ليت وهل", "0", "يتعجب قياسياً على وزن (ما أفعلَه) و(أفعِلْ به)."}
                };
            case "reading":
                return new String[][] {
                    {"من أهم مقومات التفكير العلمي المنضبط:", "التسرع والانطباع", "الموضوعية والاعتماد على الدليل والتجربة", "تكرار الشائعات", "تجنب النقد", "1", "يقوم المنهج العلمي على الملاحظة الدقيقة والدليل التجريبي والحياد."}
                };
            default:
                return new String[][] {
                    {"تتفاعل الأحماض مع القواعد لتكوين:", "أكاسيد فقط", "ملح وماء", "هيدروكربون", "غاز النيتروجين", "1", "تفاعل التعادل بين الحمض والقاعدة ينتج ملحاً وماء."},
                    {"وحدة قياس شدة التيار الكهربائي هي:", "الفولت", "الأوم", "الأمبير", "الواط", "2", "تُقاس شدة التيار الكهربائي بوحدة الأمبير (A)."}
                };
        }
    }
}
''')

    # =========================================================================
    # 2. MainActivity.java (Flagship Multi-Tab UI: Hero Lab, Instant Stage Switcher,
    #    12 Subjects + Filters + Search, Bookmarks CRUD, Settings Editors)
    # =========================================================================
    _w(f"{pkg}/MainActivity.java", '''package com.thaker.app;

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
            .setMessage("الإصدار الاحترافي V3.5\\n• 14 كتاباً دراسياً للثالث الثانوي والتاسع\\n• 4 مختبرات علمية وهندسية ثلاثية الأبعاد\\n• ملخصات ذكية، بنك أخطاء وتتبع تقدم\\n• يعمل 100% بدون الحاجة إلى إنترنت.")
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
''')

    # =========================================================================
    # 3. SubjectActivity.java (Full Cover + Open Book + Open 3D Lab + Summary + Quiz + Units)
    # =========================================================================
    _w(f"{pkg}/SubjectActivity.java", '''package com.thaker.app;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;

public class SubjectActivity extends Activity {
    private SubjectCatalog.Info info;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeUtil.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_subject);
        FontUtil.applyArabicFont(this);

        String key = getIntent().getStringExtra("subject_key");
        info = SubjectCatalog.find(key);

        View btnBack = findViewById(R.id.btn_back_subject);
        if (btnBack != null) btnBack.setOnClickListener(v -> finish());

        TextView tvStage = findViewById(R.id.tv_subject_stage);
        TextView tvTitle = findViewById(R.id.tv_subject_title);
        ImageView ivCover = findViewById(R.id.iv_subject_cover);
        if (tvStage != null) tvStage.setText("sec".equals(info.stage) ? "الثالث الثانوي" : "الصف التاسع الأساسي");
        if (tvTitle != null) tvTitle.setText(info.title);
        if (ivCover != null) ivCover.setImageResource(info.coverRes);

        View btnBook = findViewById(R.id.btn_open_book);
        if (btnBook != null) btnBook.setOnClickListener(v -> SubjectCatalog.openTarget(this, info.isPdf() ? "pdf" : "html", info.bookTarget, info.title));

        View btnLab = findViewById(R.id.btn_open_lab);
        if (btnLab != null) {
            if (info.labFile != null) {
                btnLab.setVisibility(View.VISIBLE);
                btnLab.setOnClickListener(v -> SubjectCatalog.openTarget(this, "html", info.labFile, "مختبر " + info.title));
            } else {
                btnLab.setVisibility(View.GONE);
            }
        }

        View btnSummary = findViewById(R.id.btn_open_summary);
        if (btnSummary != null) btnSummary.setOnClickListener(v -> {
            Intent i = new Intent(this, SummaryActivity.class);
            i.putExtra("subject_key", info.key);
            startActivity(i);
        });

        View btnQuiz = findViewById(R.id.btn_start_quiz);
        if (btnQuiz != null) btnQuiz.setOnClickListener(v -> {
            Intent i = new Intent(this, QuizActivity.class);
            i.putExtra("subject_key", info.key);
            startActivity(i);
        });

        populateUnits();
        refreshMastery();
    }

    @Override
    protected void onResume() {
        super.onResume();
        refreshMastery();
    }

    private void refreshMastery() {
        int m = ThakerStore.getMastery(this, info.key);
        TextView tvPct = findViewById(R.id.tv_subject_progress_pct);
        ProgressBar pb = findViewById(R.id.pb_subject_mastery);
        if (tvPct != null) tvPct.setText("إتقان " + m + "%");
        if (pb != null) pb.setProgress(m);
    }

    private void populateUnits() {
        LinearLayout ll = findViewById(R.id.ll_units_container);
        if (ll == null) return;
        ll.removeAllViews();
        String[] units = SubjectCatalog.getUnits(info.key);
        float d = getResources().getDisplayMetrics().density;
        for (int i = 0; i < units.length; i++) {
            final int unitIdx = i + 1;
            LinearLayout row = new LinearLayout(this);
            row.setOrientation(LinearLayout.HORIZONTAL);
            row.setGravity(Gravity.CENTER_VERTICAL);
            row.setBackgroundResource(R.drawable.card_surface);
            row.setPadding((int)(14*d), (int)(13*d), (int)(14*d), (int)(13*d));
            LinearLayout.LayoutParams rlp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            rlp.bottomMargin = (int)(10 * d);
            row.setLayoutParams(rlp);

            TextView badge = new TextView(this);
            badge.setText(String.valueOf(unitIdx));
            badge.setTextSize(13);
            badge.setTypeface(FontUtil.getKufiBold(this));
            badge.setGravity(Gravity.CENTER);
            badge.setBackgroundResource(R.drawable.pill_mint);
            badge.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerMintText, 0xFF047857));
            badge.setLayoutParams(new LinearLayout.LayoutParams((int)(34*d), (int)(34*d)));
            row.addView(badge);

            TextView name = new TextView(this);
            name.setText("الوحدة " + unitIdx + ": " + units[i]);
            name.setTextSize(14);
            name.setTypeface(FontUtil.getKufiBold(this));
            name.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextPrimary, 0xFF0F172A));
            LinearLayout.LayoutParams nlp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
            nlp.setMarginStart((int)(12*d));
            name.setLayoutParams(nlp);
            row.addView(name);

            ImageView go = new ImageView(this);
            go.setImageResource(R.drawable.ic_chevron_left);
            go.setColorFilter(ThemeUtil.resolveColor(this, R.attr.thakerPrimary, 0xFF059669));
            go.setLayoutParams(new LinearLayout.LayoutParams((int)(20*d), (int)(20*d)));
            row.addView(go);

            row.setOnClickListener(v -> {
                if (info.isPdf()) {
                    Intent pi = new Intent(this, BookViewerActivity.class);
                    pi.putExtra("book_key", info.bookTarget.substring(4));
                    pi.putExtra("unit_num", unitIdx);
                    startActivity(pi);
                } else {
                    SubjectCatalog.openTarget(this, "html", info.bookTarget + "#unit=" + unitIdx, info.title);
                }
            });
            ll.addView(row);
        }
    }
}
''')

    # =========================================================================
    # 4. ProgressActivity.java (Weekly Streak Strip + Medals + Expanded Mastery)
    # =========================================================================
    _w(f"{pkg}/ProgressActivity.java", '''package com.thaker.app;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;
import android.widget.Toast;

public class ProgressActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeUtil.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_progress);
        FontUtil.applyArabicFont(this);

        View btnBack = findViewById(R.id.btn_back_progress);
        if (btnBack != null) btnBack.setOnClickListener(v -> finish());

        refreshStats();
    }

    @Override
    protected void onResume() {
        super.onResume();
        refreshStats();
    }

    private void refreshStats() {
        boolean isSec = "sec".equals(ThakerStore.getStage(this));
        String[] stageKeys = isSec ? SubjectCatalog.allSecKeys() : SubjectCatalog.allPrepKeys();
        int overall = ThakerStore.getOverallMastery(this, stageKeys);

        RingProgressView ring = findViewById(R.id.ring_overall);
        TextView tvRing = findViewById(R.id.tv_ring_pct);
        TextView tvQuizzes = findViewById(R.id.tv_stats_quizzes);
        TextView tvAcc = findViewById(R.id.tv_stats_accuracy);
        TextView tvStreak = findViewById(R.id.tv_stats_streak);

        if (ring != null) ring.setProgress(overall);
        if (tvRing != null) tvRing.setText(overall + "%");
        if (tvQuizzes != null) tvQuizzes.setText("الاختبارات المنجزة: " + ThakerStore.getQuizzesCount(this));
        if (tvAcc != null) tvAcc.setText("دقة الإجابات: " + ThakerStore.getOverallAccuracy(this) + "%");
        if (tvStreak != null) tvStreak.setText("سلسلة النشاط: " + ThakerStore.getStreak(this) + " يوم");

        renderWeekStrip();

        Button btnMist = findViewById(R.id.btn_review_mistakes);
        if (btnMist != null) {
            int mCnt = ThakerStore.getMistakes(this).length();
            btnMist.setText(mCnt == 0 ? "بنك الأخطاء فارغ — أحسنت!" : "مراجعة بنك الأخطاء (" + mCnt + " سؤال)");
            btnMist.setOnClickListener(v -> {
                if (ThakerStore.getMistakes(this).length() == 0) {
                    Toast.makeText(this, "لا توجد أخطاء مسجلة لمراجعتها!", Toast.LENGTH_SHORT).show();
                } else {
                    Intent i = new Intent(this, QuizActivity.class);
                    i.putExtra("mode", "mistakes");
                    startActivity(i);
                }
            });
        }

        LinearLayout llMastery = findViewById(R.id.ll_mastery_list);
        if (llMastery != null) {
            llMastery.removeAllViews();
            float d = getResources().getDisplayMetrics().density;
            for (final SubjectCatalog.Info info : SubjectCatalog.byStage(isSec ? "sec" : "prep")) {
                int m = ThakerStore.getMastery(this, info.key);
                LinearLayout row = new LinearLayout(this);
                row.setOrientation(LinearLayout.HORIZONTAL);
                row.setGravity(Gravity.CENTER_VERTICAL);
                row.setBackgroundResource(R.drawable.card_surface);
                row.setPadding((int)(12*d), (int)(11*d), (int)(12*d), (int)(11*d));
                LinearLayout.LayoutParams rlp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
                rlp.bottomMargin = (int)(9 * d);
                row.setLayoutParams(rlp);

                ImageView iv = new ImageView(this);
                iv.setImageResource(info.iconRes);
                iv.setLayoutParams(new LinearLayout.LayoutParams((int)(38*d), (int)(38*d)));
                row.addView(iv);

                LinearLayout mid = new LinearLayout(this);
                mid.setOrientation(LinearLayout.VERTICAL);
                LinearLayout.LayoutParams mlp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
                mlp.setMarginStart((int)(10*d));
                mid.setLayoutParams(mlp);

                LinearLayout top = new LinearLayout(this);
                top.setOrientation(LinearLayout.HORIZONTAL);
                TextView tName = new TextView(this);
                tName.setText(info.title);
                tName.setTextSize(14);
                tName.setTypeface(FontUtil.getKufiBold(this));
                tName.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextPrimary, 0xFF0F172A));
                tName.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
                top.addView(tName);

                TextView tPct = new TextView(this);
                tPct.setText(m + "%");
                tPct.setTextSize(13);
                tPct.setTypeface(FontUtil.getKufiBold(this));
                tPct.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerPrimary, 0xFF059669));
                top.addView(tPct);
                mid.addView(top);

                ProgressBar pb = new ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal);
                pb.setMax(100);
                pb.setProgress(m);
                pb.setProgressDrawable(getResources().getDrawable(R.drawable.progress_mini_emerald, getTheme()));
                LinearLayout.LayoutParams plp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, (int)(6*d));
                plp.topMargin = (int)(6*d);
                pb.setLayoutParams(plp);
                mid.addView(pb);
                row.addView(mid);

                row.setOnClickListener(v -> {
                    Intent i = new Intent(this, SubjectActivity.class);
                    i.putExtra("subject_key", info.key);
                    startActivity(i);
                });
                llMastery.addView(row);
            }
        }
    }

    private void renderWeekStrip() {
        LinearLayout ll = findViewById(R.id.ll_week_days);
        if (ll == null) return;
        ll.removeAllViews();
        boolean[] active = ThakerStore.getWeekActivityMask(this);
        String[] labels = { "-6", "-5", "-4", "-3", "-2", "أمس", "اليوم" };
        float d = getResources().getDisplayMetrics().density;
        for (int i = 0; i < 7; i++) {
            LinearLayout col = new LinearLayout(this);
            col.setOrientation(LinearLayout.VERTICAL);
            col.setGravity(Gravity.CENTER);
            col.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));

            ImageView badge = new ImageView(this);
            badge.setImageResource(R.drawable.ic_check);
            badge.setPadding((int)(7*d), (int)(7*d), (int)(7*d), (int)(7*d));
            badge.setBackgroundResource(active[i] ? R.drawable.bg_segment_active : R.drawable.pill_gray);
            badge.setColorFilter(active[i] ? 0xFFFFFFFF : ThemeUtil.resolveColor(this, R.attr.thakerTextMuted, 0xFF94A3B8));
            badge.setAlpha(active[i] ? 1f : 0.4f);
            badge.setLayoutParams(new LinearLayout.LayoutParams((int)(32*d), (int)(32*d)));
            col.addView(badge);

            TextView lbl = new TextView(this);
            lbl.setText(labels[i]);
            lbl.setTextSize(10);
            lbl.setTypeface(FontUtil.getSansMedium(this));
            lbl.setTextColor(ThemeUtil.resolveColor(this, active[i] ? R.attr.thakerPrimary : R.attr.thakerTextMuted, 0xFF64748B));
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.WRAP_CONTENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            lp.topMargin = (int)(4*d);
            lbl.setLayoutParams(lp);
            col.addView(lbl);
            ll.addView(col);
        }
    }
}
''')

    # =========================================================================
    # 5. SummaryActivity.java (Rounded Emerald Accent Pill + Cover + Open Book)
    # =========================================================================
    _w(f"{pkg}/SummaryActivity.java", '''package com.thaker.app;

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
''')

    # =========================================================================
    # 6. QuizActivity.java (Arabic Letters أ ب ج د + Theme-Safe Feedback + In-Screen Result)
    # =========================================================================
    _w(f"{pkg}/QuizActivity.java", '''package com.thaker.app;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;
import org.json.JSONArray;
import org.json.JSONObject;

public class QuizActivity extends Activity {
    private String subjKey = "chem_12";
    private boolean mistakesMode = false;
    private JSONArray questions;
    private int idx = 0;
    private int score = 0;
    private boolean answered = false;
    private final String[] arLetters = { "أ", "ب", "ج", "د" };

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeUtil.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_quiz);
        FontUtil.applyArabicFont(this);

        View btnBack = findViewById(R.id.btn_back_quiz);
        if (btnBack != null) btnBack.setOnClickListener(v -> finish());

        subjKey = getIntent().getStringExtra("subject_key");
        if (subjKey == null || subjKey.isEmpty()) subjKey = "chem_12";
        mistakesMode = "mistakes".equals(getIntent().getStringExtra("mode"));

        SubjectCatalog.Info info = SubjectCatalog.find(subjKey);
        TextView tvSubj = findViewById(R.id.tv_quiz_subject);
        if (tvSubj != null) {
            tvSubj.setText(mistakesMode ? "مراجعة بنك الأخطاء" : ("اختبار " + info.title));
        }

        questions = mistakesMode ? ThakerStore.getMistakes(this) : SubjectCatalog.getQuestions(subjKey);
        if (questions == null || questions.length() == 0) {
            questions = SubjectCatalog.getQuestions(subjKey);
        }

        Button btnNext = findViewById(R.id.btn_next_q);
        if (btnNext != null) {
            btnNext.setOnClickListener(v -> {
                idx++;
                if (idx >= questions.length()) {
                    showFinalResultScreen();
                } else {
                    renderCurrentQuestion();
                }
            });
        }

        Button btnRetry = findViewById(R.id.btn_result_retry);
        if (btnRetry != null) btnRetry.setOnClickListener(v -> {
            idx = 0;
            score = 0;
            findViewById(R.id.ll_quiz_play).setVisibility(View.VISIBLE);
            findViewById(R.id.ll_quiz_result).setVisibility(View.GONE);
            renderCurrentQuestion();
        });

        Button btnDone = findViewById(R.id.btn_result_done);
        if (btnDone != null) btnDone.setOnClickListener(v -> finish());

        renderCurrentQuestion();
    }

    private void renderCurrentQuestion() {
        answered = false;
        View boxExplain = findViewById(R.id.box_explain);
        View btnNext = findViewById(R.id.btn_next_q);
        if (boxExplain != null) boxExplain.setVisibility(View.GONE);
        if (btnNext != null) btnNext.setVisibility(View.GONE);

        int total = Math.max(1, questions.length());
        TextView tvCnt = findViewById(R.id.tv_quiz_counter);
        TextView tvLiveScore = findViewById(R.id.tv_quiz_score_live);
        ProgressBar pb = findViewById(R.id.pb_quiz);
        if (tvCnt != null) tvCnt.setText("السؤال " + (idx + 1) + " من " + total);
        if (tvLiveScore != null) tvLiveScore.setText((score * 10) + " نقطة");
        if (pb != null) pb.setProgress(Math.round(((idx + 1) * 100f) / total));

        final JSONObject q = questions.optJSONObject(idx);
        if (q == null) return;

        TextView tvQ = findViewById(R.id.tv_question);
        if (tvQ != null) tvQ.setText(q.optString("q"));

        LinearLayout llOpts = findViewById(R.id.ll_options);
        if (llOpts == null) return;
        llOpts.removeAllViews();

        JSONArray opts = q.optJSONArray("opts");
        final int correctIdx = q.optInt("ans", 0);
        float d = getResources().getDisplayMetrics().density;

        for (int i = 0; opts != null && i < opts.length(); i++) {
            final int optIdx = i;
            LinearLayout row = new LinearLayout(this);
            row.setOrientation(LinearLayout.HORIZONTAL);
            row.setGravity(Gravity.CENTER_VERTICAL);
            row.setBackgroundResource(R.drawable.quiz_opt_idle);
            row.setPadding((int)(14*d), (int)(13*d), (int)(14*d), (int)(13*d));
            LinearLayout.LayoutParams rlp = new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            rlp.bottomMargin = (int)(10 * d);
            row.setLayoutParams(rlp);

            TextView letter = new TextView(this);
            letter.setText(i < arLetters.length ? arLetters[i] : String.valueOf(i + 1));
            letter.setTextSize(14);
            letter.setGravity(Gravity.CENTER);
            letter.setTypeface(FontUtil.getKufiBold(this));
            letter.setBackgroundResource(R.drawable.pill_gray);
            letter.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerPrimary, 0xFF059669));
            letter.setLayoutParams(new LinearLayout.LayoutParams((int)(34*d), (int)(34*d)));
            row.addView(letter);

            TextView optText = new TextView(this);
            optText.setText(opts.optString(i));
            optText.setTextSize(15);
            optText.setTypeface(FontUtil.getSansMedium(this));
            optText.setTextColor(ThemeUtil.resolveColor(this, R.attr.thakerTextPrimary, 0xFF0F172A));
            LinearLayout.LayoutParams olp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
            olp.setMarginStart((int)(12*d));
            optText.setLayoutParams(olp);
            row.addView(optText);

            row.setOnClickListener(v -> {
                if (answered) return;
                answered = true;
                boolean isRight = (optIdx == correctIdx);
                if (isRight) score++;
                else if (!mistakesMode) ThakerStore.saveMistake(this, q);

                for (int j = 0; j < llOpts.getChildCount(); j++) {
                    View child = llOpts.getChildAt(j);
                    if (j == correctIdx) {
                        child.setBackgroundResource(R.drawable.quiz_opt_right);
                    } else if (j == optIdx) {
                        child.setBackgroundResource(R.drawable.quiz_opt_wrong);
                    }
                }
                TextView tvLive = findViewById(R.id.tv_quiz_score_live);
                if (tvLive != null) tvLive.setText((score * 10) + " نقطة");

                TextView expTitle = findViewById(R.id.tv_explain_title);
                TextView expBody = findViewById(R.id.tv_explain_body);
                if (expTitle != null) expTitle.setText(isRight ? "إجابة صحيحة! أحسنت" : "تعلّم القاعدة الصحيحة");
                if (expBody != null) expBody.setText(q.optString("exp"));
                if (boxExplain != null) boxExplain.setVisibility(View.VISIBLE);
                if (btnNext != null) {
                    ((Button) btnNext).setText(idx + 1 >= questions.length() ? "عرض النتيجة النهائية" : "السؤال التالي");
                    btnNext.setVisibility(View.VISIBLE);
                }
            });
            llOpts.addView(row);
        }
    }

    private void showFinalResultScreen() {
        int total = Math.max(1, questions.length());
        int pct = Math.round((score * 100f) / total);
        if (!mistakesMode) {
            ThakerStore.recordQuizResult(this, subjKey, score, total);
        } else if (score == total) {
            ThakerStore.clearMistakes(this);
        }

        findViewById(R.id.ll_quiz_play).setVisibility(View.GONE);
        findViewById(R.id.ll_quiz_result).setVisibility(View.VISIBLE);

        RingProgressView ring = findViewById(R.id.ring_quiz_score);
        TextView tvPct = findViewById(R.id.tv_result_pct);
        TextView tvTitle = findViewById(R.id.tv_result_title);
        TextView tvSub = findViewById(R.id.tv_result_subtitle);
        TextView tvCor = findViewById(R.id.tv_result_correct);
        TextView tvWrg = findViewById(R.id.tv_result_wrong);
        Button btnMist = findViewById(R.id.btn_result_review_mistakes);

        if (ring != null) ring.setProgress(pct);
        if (tvPct != null) tvPct.setText(pct + "%");
        if (tvTitle != null) tvTitle.setText(pct >= 80 ? "ممتاز! تفوق باهر" : (pct >= 50 ? "أداء جيد! استمر بالتقدم" : "تحتاج مراجعة مركزة"));
        if (tvSub != null) tvSub.setText("حصلت على " + score + " من أصل " + total + " أسئلة صحيحة");
        if (tvCor != null) tvCor.setText(String.valueOf(score));
        if (tvWrg != null) tvWrg.setText(String.valueOf(total - score));

        if (btnMist != null) {
            int rem = ThakerStore.getMistakes(this).length();
            if (rem > 0 && !mistakesMode) {
                btnMist.setVisibility(View.VISIBLE);
                btnMist.setOnClickListener(v -> {
                    Intent i = new Intent(this, QuizActivity.class);
                    i.putExtra("mode", "mistakes");
                    startActivity(i);
                    finish();
                });
            } else {
                btnMist.setVisibility(View.GONE);
            }
        }
    }
}
''')
    print("✓ Wrote V2/V3 Flagship Java Screens (SubjectCatalog, Main, Subject, Progress, Summary, Quiz).")
