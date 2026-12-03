#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Grade 12 Arabic reading and grammar interactive data packs."""
import glob
import json
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_ROOT = os.path.join(BASE_DIR, "data", "curriculum", "grade12")
ANDROID_ROOT = os.path.join(BASE_DIR, "thaker-android-src", "assets", "data", "curriculum", "grade12")

BOOKS = {
    "arabic_reading": {
        "bundle_var": "window.THAKER_CURRICULUM_G12_ARABIC_READING",
        "pack_id": "arabic-reading-g12-interactive-2026",
        "title": "القراءة - الصف الثالث الثانوي",
        "official_pdf": "القراءة-ثالث-ثانوي.pdf",
        "total_pdf_pages": 115,
        "start_pdf": 7,
        "end_pdf": 115,
        "offset": -2,
        "toc_pdf_pages": [7, 8],
        "toc_book_pages": [5, 6],
        "ocr_dir": "/tmp/opencode/islamic_ocr/reading",
        "sections": [
            {"id": "r1", "order": 1, "title": "نصوص القراءة المقررة", "short_desc": "نصوص قرآنية وأدبية واجتماعية وعلمية مع تطبيقات القراءة والتحليل.", "page_start": 7, "page_end": 113, "pdf_start": 9, "pdf_end": 115},
        ],
        "topics": [
            ("r1", 1, "r01", "من آيات الله في الخلق", "قرآن كريم", 9),
            ("r1", 2, "r02", "النور الذي اتبعوه", "مقالة", 13),
            ("r1", 3, "r03", "صنعاء في ذاكرة أديب", "سيرة ذاتية", 21),
            ("r1", 4, "r04", "لماذا أهوى القراءة", "مقالة", 31),
            ("r1", 5, "r05", "الإنترنت وثورة المعلومات", "مقالة علمية", 37),
            ("r1", 6, "r06", "استشراف المستقبل", "مقالة", 44),
            ("r1", 7, "r07", "العولمة", "مقالة", 50),
            ("r1", 8, "r08", "المقاييس الأدبية", "مقالة أدبية", 57),
            ("r1", 9, "r09", "سلامة الصدر من الأحقاد", "مقالة", 64),
            ("r1", 10, "r10", "مكانة العلماء المسلمين في تاريخ العلم", "مقالة", 72),
            ("r1", 11, "r11", "الإيمان في حياة الشباب", "مقالة", 78),
            ("r1", 12, "r12", "فتية القدس", "شعر", 84),
            ("r1", 13, "r13", "الإيدز", "مقالة علمية", 89),
            ("r1", 14, "r14", "احترام المرأة", "مقالة", 96),
            ("r1", 15, "r15", "البيان", "مقالة أدبية", 105),
        ],
        "glossary": [
            ("القراءة الواعية", "قراءة تجمع بين فهم المعنى وتذوق الأسلوب وربط النص بواقعه."),
            ("البيان", "أسلوب أدبي يوضح المعنى ويجلوه بالصورة والتركيب المؤثر."),
            ("العولمة", "اتجاه يجعل العالم متقارباً في الاتصال والاقتصاد والثقافة مع فوائد ومخاطر."),
            ("استشراف المستقبل", "دراسة الاحتمالات المستقبلية وتهيئة الوسائل لمواجهتها أو الاستفادة منها."),
        ],
    },
    "arabic_grammar": {
        "bundle_var": "window.THAKER_CURRICULUM_G12_ARABIC_GRAMMAR",
        "pack_id": "arabic-grammar-g12-interactive-2026",
        "title": "النحو والصرف - الصف الثالث الثانوي",
        "official_pdf": "النحووالصرف3ث (1).pdf",
        "total_pdf_pages": 206,
        "start_pdf": 4,
        "end_pdf": 206,
        "offset": 3,
        "toc_pdf_pages": [2, 3],
        "toc_book_pages": [5, 6],
        "ocr_dir": "/tmp/opencode/islamic_ocr/grammar",
        "sections": [
            {"id": "g1", "order": 1, "title": "المفاعيل والمستثنى", "short_desc": "المفعول المطلق والمفعول لأجله والمفعول فيه والمفعول معه والمستثنى.", "page_start": 7, "page_end": 58, "pdf_start": 4, "pdf_end": 55},
            {"id": "g2", "order": 2, "title": "الحال والتمييز والعدد", "short_desc": "الحال والتمييز والعدد ومعدوده وما يصاغ منه.", "page_start": 59, "page_end": 106, "pdf_start": 56, "pdf_end": 103},
            {"id": "g3", "order": 3, "title": "الأساليب والتوابع", "short_desc": "النداء والندبة والاستغاثة والاختصاص والنعت وعطف النسق والبدل والتوكيد والنسب.", "page_start": 107, "page_end": 169, "pdf_start": 104, "pdf_end": 166},
            {"id": "g4", "order": 4, "title": "الجمل والإعراب والمعجم", "short_desc": "إعراب أدوات الاستفهام والجمل التي لها محل والتي لا محل لها والكشف في المعجمات.", "page_start": 170, "page_end": 209, "pdf_start": 167, "pdf_end": 206},
        ],
        "topics": [
            ("g1", 1, "g01", "تطبيقات عامة على ما سبقت دراسته", 4),
            ("g1", 2, "g02", "المفعول المطلق", 9),
            ("g1", 3, "g03", "المفعول لأجله", 16),
            ("g1", 4, "g04", "المفعول فيه", 21),
            ("g1", 5, "g05", "المفعول معه", 31),
            ("g1", 6, "g06", "تطبيقات على ما سبق", 41),
            ("g1", 7, "g07", "المستثنى بـ (إلا) وغير وسوى", 45),
            ("g1", 8, "g08", "المستثنى بـ (خلا وعدا وحاشا)", 52),
            ("g1", 9, "g09", "الاسم وأنواعه", 56),
            ("g2", 10, "g10", "الحال وتعدد الحال", 66),
            ("g2", 11, "g11", "تطبيقات على ما سبق", 71),
            ("g2", 12, "g12", "التمييز وأحكامه", 75),
            ("g2", 13, "g13", "العدد ومعدوده", 82),
            ("g2", 14, "g14", "ما يصاغ من العدد على وزن فاعل", 92),
            ("g2", 15, "g15", "تعريف العدد", 97),
            ("g2", 16, "g16", "تطبيقات على ما سبق", 101),
            ("g3", 17, "g17", "النداء", 104),
            ("g3", 18, "g18", "الندبة والاستغاثة", 111),
            ("g3", 19, "g19", "أسلوبا الاختصاص ولا سيما", 116),
            ("g3", 20, "g20", "النعت", 123),
            ("g3", 21, "g21", "تطبيقات على ما سبق", 131),
            ("g3", 22, "g22", "عطف النسق", 134),
            ("g3", 23, "g23", "البدل", 143),
            ("g3", 24, "g24", "التوكيد", 149),
            ("g3", 25, "g25", "النسب", 156),
            ("g3", 26, "g26", "تطبيقات على ما سبق", 164),
            ("g4", 27, "g27", "إعراب أدوات الاستفهام", 167),
            ("g4", 28, "g28", "الجمل التي لها محل من الإعراب", 177),
            ("g4", 29, "g29", "الجمل التي لا محل لها من الإعراب", 184),
            ("g4", 30, "g30", "الكشف في المعجمات", 191),
            ("g4", 31, "g31", "تطبيقات عامة على ما سبق", 197),
        ],
        "glossary": [
            ("المفعول المطلق", "مصدر منصوب يذكر بعد فعله لتوكيده أو بيان نوعه أو عدده."),
            ("المفعول لأجله", "مصدر قلبي منصوب يبين سبب حدوث الفعل."),
            ("المفعول فيه", "اسم منصوب يدل على زمان أو مكان وقوع الفعل."),
            ("المفعول معه", "اسم منصوب بعد واو بمعنى مع مسبوقة بفعل أو شبهه."),
            ("المستثنى", "اسم يخرج من حكم عام بواسطة أداة استثناء."),
            ("الحال", "اسم نكرة منصوب يبين هيئة صاحبه عند وقوع الفعل."),
            ("التمييز", "اسم نكرة منصوب يزيل إبهام ما قبله."),
            ("النعت", "تابع يصف منعوته ويبين صفة من صفاته."),
            ("البدل", "تابع يحل محل متبوعه أو جزء منه في الحكم الإعرابي."),
            ("التوكيد", "تابع يزيل الشك ويقوي الكلام."),
        ],
    },
}


def clean_line(line):
    line = re.sub(r"[\u200e\u200f]", "", line)
    line = re.sub(r"\s+", " ", line).strip(" -–_=.،")
    if len(line) < 12:
        return ""
    if re.fullmatch(r"[|\-–_=.\s0-9«»<>:/()\[\]#]+", line):
        return ""
    if sum(ch.isalpha() for ch in line) < max(8, len(line) * 0.38):
        return ""
    if re.search(r"(.)\1{4,}", line):
        return ""
    if "http" in line or "www." in line:
        return ""
    return line


def load_source(name, cfg):
    source_path = os.path.join(DATA_ROOT, name, "source_text.json")
    if os.path.exists(source_path):
        with open(source_path, encoding="utf-8") as f:
            return json.load(f)
    data = {}
    for path in sorted(glob.glob(os.path.join(cfg["ocr_dir"], "page_*.txt"))):
        pdf_page = int(re.search(r"page_(\d+)", path).group(1))
        with open(path, encoding="utf-8", errors="ignore") as f:
            lines = [clean_line(line) for line in f]
        data[str(pdf_page)] = [line for line in lines if line]
    os.makedirs(os.path.join(DATA_ROOT, name), exist_ok=True)
    with open(source_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return data


def book_page(cfg, pdf_page):
    return pdf_page + cfg["offset"]


def pdf_page(cfg, value):
    return value - cfg["offset"]


def topic_end(topics, index):
    if index + 1 < len(topics):
        return topics[index + 1][-1] - 1
    return None


def build_topics(cfg):
    topics = []
    raw = cfg["topics"]
    for index, row in enumerate(raw):
        section, order, topic_id, title, *rest = row
        start = rest[-1]
        end = topic_end(raw, index) or cfg["end_pdf"]
        if len(rest) == 2:
            genre = rest[0]
        else:
            genre = "درس"
        topics.append({
            "id": topic_id,
            "order": order,
            "sectionId": section,
            "title": title,
            "author": "",
            "genre": genre,
            "page_start": book_page(cfg, start),
            "page_end": book_page(cfg, end),
            "pdf_start": start,
            "pdf_end": end,
            "short_desc": f"{title} — يبدأ في ص {book_page(cfg, start)}.",
            "source": "official_table_of_contents",
        })
    return topics


def topic_for_pdf(topics, value):
    for topic in topics:
        if topic["pdf_start"] <= value <= topic["pdf_end"]:
            return topic
    return topics[0]


def build_pages(name, cfg, topics):
    pages = []
    for value in range(cfg["start_pdf"], cfg["end_pdf"] + 1):
        topic = topic_for_pdf(topics, value)
        book = book_page(cfg, value)
        pages.append({
            "page_id": f"{name}-p{book:03d}",
            "book_page": book,
            "pdf_page": value,
            "type": "toc" if value in cfg["toc_pdf_pages"] else "lesson",
            "title": topic["title"] if value not in cfg["toc_pdf_pages"] else "الفهرس",
            "section_id": topic["sectionId"],
            "topic_id": topic["id"],
            "image": f"assets/curriculum/grade12/{name}/pages/page_{value:03d}_opt.jpg",
            "image_full": f"assets/curriculum/grade12/{name}/pages/page_{value:03d}.jpg",
            "aspect_ratio": 0.7078,
        })
    return pages


def paragraphs_for(cfg, source, topic):
    result = []
    for value in range(topic["pdf_start"], topic["pdf_end"] + 1):
        for line in source.get(str(value), []):
            if len(line) >= 24 and line not in result:
                result.append(line)
        if len(result) >= 6:
            break
    return result


def build_explanations(cfg, topics, source):
    result = {}
    for topic in topics:
        paragraphs = paragraphs_for(cfg, source, topic)
        summary = " ".join(paragraphs[:3]) or topic["short_desc"]
        result[f"exp-{topic['id']}"] = {
            "id": f"exp-{topic['id']}",
            "title": f"شرح: {topic['title']}",
            "original_text": f"{topic['title']} — من ص {topic['page_start']} إلى ص {topic['page_end']}.",
            "levels": {
                "basic": summary[:420],
                "intermediate": " ".join(paragraphs[:5])[:820],
                "advanced": " ".join(paragraphs[:8])[:1200],
            },
            "chemical_equations": [],
            "math_equations": [],
            "tts_text": f"{topic['title']}. {summary[:500]}",
            "source_note": "الشرح مستخرج من نص الصفحات الأصلية بعد المعالجة، والصورة الأصلية هي المرجع.",
        }
    return result


def build_interactions(name, cfg, topics):
    result = {}
    for value in range(cfg["start_pdf"], cfg["end_pdf"] + 1):
        topic = topic_for_pdf(topics, value)
        page_id = f"{name}-p{book_page(cfg, value):03d}"
        result[page_id] = [{
            "id": f"hs-{page_id}-explain",
            "type": "explainable_text",
            "explanation_ref": f"exp-{topic['id']}",
            "indicator_label": "شرح الدرس",
            "highlight_color": "rgba(2, 132, 199, 0.12)",
            "bounds": {"x": 0.30, "y": 0.925, "w": 0.40, "h": 0.045},
        }]
        if value == topic["pdf_end"]:
            result[page_id].append({
                "id": f"hs-{page_id}-quiz",
                "type": "assessment",
                "assessment_ref": f"quiz-{topic['sectionId']}",
                "indicator_label": "اختبر فهمك",
                "highlight_color": "rgba(16, 185, 129, 0.12)",
                "bounds": {"x": 0.72, "y": 0.925, "w": 0.24, "h": 0.045},
            })
    return result


def build_assessments(cfg, topics):
    result = {}
    for section in cfg["sections"]:
        section_topics = [topic for topic in topics if topic["sectionId"] == section["id"]]
        questions = []
        for index, topic in enumerate(section_topics):
            others = [item for item in section_topics if item["id"] != topic["id"]]
            correct = topic["title"]
            prompt = f"ما عنوان الدرس الذي يبدأ في ص {topic['page_start']}؟"
            correct_option = {"text": correct}
            wrong_options = [
                {"text": other["title"], "why_wrong": f"هذا عنوان درس آخر يبدأ في ص {other['page_start']}."}
                for other in others[:3]
            ]
            answer = index % (len(wrong_options) + 1)
            options = wrong_options[:answer] + [correct_option] + wrong_options[answer:]
            questions.append({
                "id": f"ql-{topic['sectionId']}-{index + 1:02d}",
                "unitId": topic["sectionId"],
                "lessonId": topic["id"],
                "page": topic["page_start"],
                "difficulty": ["easy", "medium", "hard"][index % 3],
                "skillId": ["recall", "analysis", "application", "analysis"][index % 4],
                "q": prompt,
                "options": options,
                "answer": answer,
                "explain": f"فهرس الكتاب يثبت أن {topic['title']} يبدأ في ص {topic['page_start']}.",
            })
        result[f"quiz-{section['id']}"] = questions
    return result


def build_lessons(cfg, topics):
    return [{
        "id": topic["id"],
        "unitId": topic["sectionId"],
        "order": topic["order"],
        "title": topic["title"],
        "pages": [topic["page_start"], topic["page_end"]],
        "pdf_pages": [topic["pdf_start"], topic["pdf_end"]],
    } for topic in topics]


def build_manifest(name, cfg):
    return {
        "schema_version": "2.0.0",
        "pack_id": cfg["pack_id"],
        "subject": name,
        "grade": 12,
        "edition": {
            "title": cfg["title"],
            "ministry": "الجمهورية اليمنية - وزارة التربية والتعليم - قطاع المناهج",
            "curriculum_version": "1447هـ - 2026م",
            "official_pdf": cfg["official_pdf"],
            "total_pdf_pages": cfg["total_pdf_pages"],
            "start_pdf_page": cfg["start_pdf"],
            "end_pdf_page": cfg["end_pdf"],
            "total_book_pages": len(range(cfg["start_pdf"], cfg["end_pdf"] + 1)),
            "page_offset": f"book_page = pdf_page {cfg['offset']:+d}",
            "toc_pdf_pages": cfg["toc_pdf_pages"],
            "toc_book_pages": cfg["toc_book_pages"],
        },
        "features": {
            "original_page_rendering": True,
            "interactive_overlays": True,
            "smart_text_bottom_sheet": True,
            "offline_reading": True,
            "offline_audio_synthesis": True,
            "multi_student_profiles": True,
        },
        "data_files": [
            "manifest.json", "sections.json", "pages.json", "topics.json",
            "lessons.json", "interactions.json", "explanations.json",
            "assessments.json", "glossary.json", "source_text.json", "data_bundle.js",
        ],
    }


def dump_json(directory, name, data):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, name), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def build_book(name, cfg):
    source = load_source(name, cfg)
    topics = build_topics(cfg)
    payload = {
        "manifest": build_manifest(name, cfg),
        "sections": cfg["sections"],
        "pages": build_pages(name, cfg, topics),
        "topics": topics,
        "lessons": build_lessons(cfg, topics),
        "interactions": build_interactions(name, cfg, topics),
        "explanations": build_explanations(cfg, topics, source),
        "assessments": build_assessments(cfg, topics),
        "glossary": [{
            "id": f"term-{name}-{index + 1:02d}",
            "term": term,
            "definition": definition,
            "source": "educational_addition",
        } for index, (term, definition) in enumerate(cfg["glossary"])],
        "source_text": source,
    }
    for directory in (os.path.join(DATA_ROOT, name), os.path.join(ANDROID_ROOT, name)):
        for key in ("manifest", "sections", "pages", "topics", "lessons", "interactions", "explanations", "assessments", "glossary", "source_text"):
            dump_json(directory, f"{key}.json", payload[key])
        with open(os.path.join(directory, "data_bundle.js"), "w", encoding="utf-8") as f:
            f.write(f"{cfg['bundle_var']} = ")
            json.dump(payload, f, ensure_ascii=False, indent=2)
            f.write(";\n")
    total_questions = sum(len(value) for value in payload["assessments"].values())
    print(f"[✓] {name}: {len(payload['pages'])} pages, {len(topics)} lessons, {total_questions} questions.")


def main():
    for name, cfg in BOOKS.items():
        build_book(name, cfg)


if __name__ == "__main__":
    main()
