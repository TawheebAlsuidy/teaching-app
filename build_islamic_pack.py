#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build offline interactive data bundles for Grade 12 Islamic textbooks."""
import glob
import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from build_quran_pack import _enrich_verse_entry
from islamic_lesson_meta import BOOKS

DATA_DIR = os.path.join(BASE_DIR, "data", "curriculum", "grade12")
ANDROID_DATA_DIR = os.path.join(BASE_DIR, "thaker-android-src", "assets", "data", "curriculum", "grade12")
AUDIO_DIR = os.path.join(BASE_DIR, "assets", "curriculum", "grade12", "quran", "audio")
SOURCE = os.path.join(DATA_DIR, "islamic_source_text.json")

PAGE_RANGE = {
    "iman": (4, 82, -2),
    "hadith": (4, 71, 0),
    "fikh": (4, 75, 0),
}


def parse_ref(ref):
    s, a = ref.split(":")
    return int(s), int(a)


def available_verses():
    out = set()
    for fn in glob.glob(os.path.join(AUDIO_DIR, "*.mp3")):
        b = os.path.basename(fn)[:-4]
        out.add((int(b[:3]), int(b[3:])))
    return out


def build_verse_catalog():
    catalog = {}
    for s, a in sorted(available_verses()):
        catalog[f"{s}:{a}"] = _enrich_verse_entry(s, a)
    return catalog


def citation(s, a, catalog):
    key = f"{s}:{a}"
    v = catalog.get(key)
    if not v:
        return None
    return {
        "surah": s,
        "ayah": a,
        "start": a,
        "end": a,
        "snippet": v["simple"][:120],
        "simple": v["simple"],
        "ref": key,
    }


def mcq(qid, question, correct, distractors, explain, answer_index=0):
    options = [{"text": correct}]
    for i, wrong in enumerate(distractors):
        options.append({"text": wrong, "why_wrong": "الإجابة الصحيحة هي: " + correct})
    return {
        "id": qid,
        "q": question,
        "options": options[:4],
        "answer": answer_index % len(options[:4]),
        "explain": explain,
    }


def build_book(key, meta, source_lessons, catalog):
    prefix = {"iman": "im", "hadith": "hd", "fikh": "fi"}[key]
    start_pdf, end_pdf, offset = PAGE_RANGE[key]
    refs_by_lesson = {}
    objectives_by_lesson = {}
    all_titles = [title for title, *_ in meta["lessons"]]

    lessons, explanations = [], {}
    glossary = {}
    unit_map = {uid: u for uid, u in ((u["id"], u) for u in meta["units"])}

    for idx, (title, primary, extras, custom_obj) in enumerate(meta["lessons"], start=1):
        lid = f"{prefix}-d{idx:02d}"
        src = source_lessons[idx - 1]
        s, a = parse_ref(primary)
        refs = []
        for ref in [primary] + [r for r in (extras or []) if r != primary]:
            rs, ra = parse_ref(ref)
            c = citation(rs, ra, catalog)
            if c and all(x["ref"] != c["ref"] for x in refs):
                refs.append(c)
        if not refs:
            raise RuntimeError(f"No offline verse for {key} lesson {idx}: {primary}")
        refs_by_lesson[lid] = refs

        objectives = custom_obj or [o for o in src["objectives"] if len(o) > 8][:4]
        if not objectives:
            objectives = [f"يبين معنى {title}", f"يشرح أهمية {title}", f"يدلل على أثر {title} في حياة المسلم"]
        objectives = objectives[:5]
        objectives_by_lesson[lid] = objectives

        axes = []
        for ai, ax in enumerate(src["axes"]):
            clean_axes = [p for p in ax["paragraphs"] if len(p) > 20][:7]
            if not clean_axes:
                continue
            ax_refs = []
            if ai == 0:
                ax_refs = refs[:2]
            elif ai < len(refs):
                ax_refs = [refs[ai]]
            axes.append({
                "heading": ax["heading"][:90],
                "page": ax["page"],
                "paragraphs": clean_axes,
                "citations": [
                    {"surah": c["surah"], "start": c["ayah"], "end": c["ayah"]}
                    for c in ax_refs
                ],
            })
        if not axes:
            axes = [{
                "heading": title,
                "page": src["p_start"],
                "paragraphs": [f"درس {title}: راجع صفحات الكتاب من ص {src['p_start']} إلى ص {src['p_end']}."],
                "citations": [{"surah": refs[0]["surah"], "start": refs[0]["ayah"], "end": refs[0]["ayah"]}],
            }]

        section_id = next(u["id"] for u in meta["units"] if lid in u["lesson_ids"])
        intro_paras = axes[0]["paragraphs"][:3]
        vocab = [
            {"phrase": term, "ref": refs[0]["ref"], "meaning": definition}
            for term, definition in meta["glossary"][(idx - 1) % len(meta["glossary"]):][:2]
        ]
        lesson = {
            "id": lid,
            "sectionId": section_id,
            "order": idx,
            "title": title,
            "surah": refs[0]["surah"],
            "ayah": refs[0]["ayah"],
            "ayah_start": refs[0]["ayah"],
            "ayah_end": refs[0]["ayah"],
            "p_start": src["p_start"],
            "p_end": src["p_end"],
            "pages": list(range(src["p_start"], src["p_end"] + 1)),
            "objectives": objectives,
            "intro": {
                "heading": title,
                "page": src["p_start"],
                "citations": [{"surah": c["surah"], "ayah": c["ayah"], "snippet": c["snippet"]} for c in refs[:2]],
                "paragraphs": intro_paras,
            },
            "axes": axes,
            "vocab": vocab,
            "editorial_notes": [f"الدرس {idx} من {meta['title_sub']} — ص {src['p_start']}–{src['p_end']}"],
            "taqwim": src.get("taqwim", [])[:5],
        }
        lessons.append(lesson)

        tts_lines = [title + "."] + objectives + [ax["heading"] + ":" for ax in axes]
        explanations[f"exp-{lid}"] = {
            "id": f"exp-{lid}",
            "title": title,
            "original_text": f"{meta['title_main']} — {title} · ص {src['p_start']}–{src['p_end']}",
            "page": src["p_start"],
            "sectionId": section_id,
            "objectives": objectives,
            "axes": axes,
            "vocab": vocab,
            "vocabulary_ids": [],
            "editorial_notes": lesson["editorial_notes"],
            "simple_explanation": " ".join(tts_lines[:5]),
            "deep_explanation": " ".join(tts_lines),
            "levels": {
                "basic": " ".join(tts_lines[:5]),
                "intermediate": " ".join(tts_lines[:10]),
                "advanced": " ".join(tts_lines),
            },
        }

    for gi, (term, definition) in enumerate(meta["glossary"], start=1):
        gid = f"{prefix}g-{gi:03d}"
        glossary[gid] = {
            "id": gid,
            "term": term,
            "definition": definition,
            "lessonId": lessons[(gi - 1) % len(lessons)]["id"],
            "ref": refs_by_lesson[lessons[(gi - 1) % len(lessons)]["id"]][0]["ref"],
            "page": lessons[(gi - 1) % len(lessons)]["p_start"],
            "source": "curriculum",
        }

    pages, interactions = [], {}
    for pdf_page in range(start_pdf, end_pdf + 1):
        book_page = pdf_page + offset
        lesson = next((l for l in lessons if l["p_start"] <= book_page <= l["p_end"]), lessons[0])
        page_id = f"{prefix}12-p{book_page:03d}"
        opt_fn = f"page_{pdf_page:03d}_opt.jpg"
        full_fn = f"page_{pdf_page:03d}.jpg"
        if not os.path.exists(os.path.join(BASE_DIR, "assets", "curriculum", "grade12", key, "pages", opt_fn)):
            raise RuntimeError(f"Missing page image: {key}/{opt_fn}")
        pages.append({
            "page_id": page_id,
            "pdf_page": pdf_page,
            "book_page": book_page,
            "unit_id": lesson["sectionId"],
            "lesson_id": lesson["id"],
            "title": f"{lesson['title']} (ص {book_page})",
            "image": f"assets/curriculum/grade12/{key}/pages/{opt_fn}",
            "image_full": f"assets/curriculum/grade12/{key}/pages/{full_fn}",
        })
        unit_quiz = f"quiz-{key}-{lesson['sectionId']}"
        interactions[page_id] = [
            {
                "id": f"hs-{page_id}-recite",
                "type": "quran_reader",
                "lesson_ref": lesson["id"],
                "indicator_label": "🎧 استمع للشاهد القرآني",
                "highlight_color": "rgba(5, 150, 105, 0.12)",
                "bounds": {"x": 0.03, "y": 0.012, "w": 0.30, "h": 0.055},
            },
            {
                "id": f"hs-{page_id}-explain",
                "type": "explainable_text",
                "explanation_ref": f"exp-{lesson['id']}",
                "indicator_label": "📖 الشرح والمعاني",
                "highlight_color": "rgba(180, 83, 9, 0.12)",
                "bounds": {"x": 0.67, "y": 0.012, "w": 0.30, "h": 0.055},
            },
            {
                "id": f"hs-{page_id}-quiz",
                "type": "assessment",
                "assessment_ref": unit_quiz,
                "indicator_label": "✍️ تقويم الوحدة",
                "highlight_color": "rgba(16, 185, 129, 0.12)",
                "bounds": {"x": 0.03, "y": 0.915, "w": 0.30, "h": 0.055},
            },
        ]

    taqwim_drills = {}
    for li, lesson in enumerate(lessons):
        lid = lesson["id"]
        refs = refs_by_lesson[lid]
        others = [l for l in lessons if l["id"] != lid]
        qs = []
        qs.append(mcq(
            f"tq-{lid}-01", f"ما أهم أهداف درس «{lesson['title']}»؟",
            lesson["objectives"][0],
            [l["objectives"][0] for l in others[:3] if l["objectives"]],
            f"من أهداف الدرس: {lesson['objectives'][0]}",
        ))
        qs.append(mcq(
            f"tq-{lid}-02", f"أي شاهد قرآني ارتبط بدرس «{lesson['title']}»؟",
            refs[0]["simple"][:80],
            [refs_by_lesson[l["id"]][0]["simple"][:80] for l in others[:3]],
            f"الشاهد: {refs[0]['simple'][:100]} ({refs[0]['ref']})",
        ))
        qs.append(mcq(
            f"tq-{lid}-03", "ما عنوان الدرس الذي يبحث في هذا الموضوع؟",
            lesson["title"],
            [l["title"] for l in others[:3]],
            f"العنوان الصحيح: {lesson['title']}",
        ))
        taqwim_drills[lid] = qs

    assessments = {}
    for unit in meta["units"]:
        uid = unit["id"]
        qs = []
        for n, lid in enumerate(unit["lesson_ids"], start=1):
            lesson = next(l for l in lessons if l["id"] == lid)
            refs = refs_by_lesson[lid]
            others = [l for l in lessons if l["id"] != lid]
            qs.append(mcq(
                f"{prefix}-{uid}-{n:02d}", f"ما المقصود بـ «{lesson['title']}»؟",
                lesson["objectives"][0],
                [l["objectives"][0] for l in others[:3] if l["objectives"]],
                lesson["objectives"][0],
            ))
            qs.append(mcq(
                f"{prefix}-{uid}-{n:02d}-b", f"أي آية وردت كشاهد في درس «{lesson['title']}»؟",
                refs[0]["simple"][:80],
                [refs_by_lesson[l["id"]][0]["simple"][:80] for l in others[:3]],
                f"{refs[0]['ref']}: {refs[0]['simple'][:100]}",
            ))
        assessments[f"quiz-{key}-{uid}"] = qs[:12]

    manifest = {
        "schema_version": "2.0.0",
        "pack_id": f"{key}-g12-interactive-2026",
        "subject": key,
        "grade": 12,
        "title": meta["title_main"],
        "subtitle": meta["title_sub"],
        "edition": "المنهج الرسمي — نسخة تفاعلية أوفلاين",
        "language": "ar",
        "source_type": "scanned_textbook_ocr",
        "tanzil_verified": True,
        "offline_audio": True,
    }

    payload = {
        "manifest": manifest,
        "units": meta["units"],
        "pages": pages,
        "lessons": lessons,
        "interactions": interactions,
        "explanations": explanations,
        "glossary": glossary,
        "assessments": assessments,
        "taqwim_drills": taqwim_drills,
        "verses": catalog,
    }

    keys = list(payload)
    for directory in (os.path.join(DATA_DIR, key), os.path.join(ANDROID_DATA_DIR, key)):
        os.makedirs(directory, exist_ok=True)
        for k in keys:
            with open(os.path.join(directory, f"{k}.json"), "w", encoding="utf-8") as f:
                json.dump(payload[k], f, ensure_ascii=False, indent=2)
        with open(os.path.join(directory, "data_bundle.js"), "w", encoding="utf-8") as f:
            f.write(f"{meta['bundle_js_var']} = ")
            json.dump(payload, f, ensure_ascii=False)
            f.write(";\n")

    bundle_kb = os.path.getsize(os.path.join(DATA_DIR, key, "data_bundle.js")) // 1024
    print(f"[✓] {key}: {len(pages)} pages, {len(lessons)} lessons, {len(catalog)} verified verses, "
          f"{len(assessments)} unit quizzes, bundle {bundle_kb} KB")


def main():
    source = json.load(open(SOURCE, encoding="utf-8"))
    catalog = build_verse_catalog()
    for key, meta in BOOKS.items():
        build_book(key, meta, source[key], catalog)


if __name__ == "__main__":
    main()
