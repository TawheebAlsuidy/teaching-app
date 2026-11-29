#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Convert the locally OCR-ed Grade 12 Islamic textbook pages into structured lesson sources."""
import json
import os
import re

OCR_DIR = "/tmp/opencode/islamic_ocr"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE_DIR, "data", "curriculum", "grade12", "islamic_source_text.json")

SPECS = {
    "iman": {
        "start_page": 4,
        "offset": -2,
        "lessons": [(9, 16), (17, 21), (22, 27), (28, 34), (35, 39), (40, 44), (45, 50),
                    (51, 56), (57, 61), (62, 65), (66, 68), (69, 74), (75, 82)],
    },
    "hadith": {
        "start_page": 4,
        "offset": 0,
        "lessons": [(11, 18), (19, 22), (23, 30), (31, 34), (35, 44), (45, 48),
                    (49, 54), (55, 58), (59, 62), (63, 71)],
    },
    "fikh": {
        "start_page": 4,
        "offset": 0,
        "lessons": [(9, 14), (15, 20), (21, 24), (25, 30), (31, 34), (35, 38), (39, 42),
                    (43, 46), (47, 52), (53, 58), (59, 62), (63, 68), (69, 75)],
    },
}

NOISE = re.compile(r"^[|؟*\-–—=_\s]*$|^\d[\d\-:/ ]{6,}$|[/-]{4,}|علا[. ]|نامع|ماغط|محص|متقط|الصفحة$")
BULLET = re.compile(r"^[\s\u200e\u200f\u0660-\u0669\u06f0-\u06f90-9.\-–—*oT]*")


def clean(line):
    line = line.strip().strip("\u200e\u200f")
    if not line or NOISE.search(line):
        return ""
    line = re.sub(r"\s+", " ", line)
    if len(line) < 3:
        return ""
    return line


def objective(line):
    text = BULLET.sub("", line).strip(" .:-")
    if len(text) < 12 or "؟" in text:
        return ""
    if not re.match(r"^ي", text):
        return ""
    return text


def parse_lesson(key, idx, start, end):
    pages = []
    for pdf_page in range(start, end + 1):
        path = os.path.join(OCR_DIR, key, f"page_{pdf_page:03d}.txt")
        if not os.path.exists(path):
            continue
        lines = [c for c in (clean(l) for l in open(path, encoding="utf-8")) if c]
        pages.append((pdf_page, lines))

    objectives = []
    collecting = False
    for _, lines in pages:
        for line in lines:
            if "يتوقع من الطالب" in line or "يتوقع من الطالب" in line.replace("الطالب", "الطالب"):
                collecting = True
                continue
            if collecting:
                obj = objective(line)
                if obj:
                    objectives.append(obj)
                elif len(line) > 70:
                    collecting = False
    objectives = list(dict.fromkeys(objectives))[:10]

    axes = []
    for pdf_page, lines in pages:
        body = []
        for line in lines:
            if "يتوقع من الطالب" in line:
                continue
            if objective(line) and len(objectives) >= 3:
                continue
            body.append(line)
        if not body:
            continue
        head = body[0] if len(body[0]) < 70 else ""
        paras = body[1:] if head else body
        if not paras:
            paras = body
        axes.append({
            "heading": head or f"من درس {idx + 1} — ص {pdf_page + SPECS[key]['offset']}",
            "page": pdf_page + SPECS[key]["offset"],
            "paragraphs": paras,
        })

    return {
        "id": f"{key[:2]}-d{idx + 1:02d}",
        "p_start": start + SPECS[key]["offset"],
        "p_end": end + SPECS[key]["offset"],
        "objectives": objectives,
        "axes": axes,
        "taqwim": [line for _, lines in pages[-2:] for line in lines if "؟" in line][:8],
    }


def main():
    out = {}
    for key, spec in SPECS.items():
        out[key] = [parse_lesson(key, i, *rng) for i, rng in enumerate(spec["lessons"])]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    for key, lessons in out.items():
        print(key, len(lessons), "lessons,", sum(len(l["axes"]) for l in lessons), "axes,",
              sum(len(l["objectives"]) for l in lessons), "objectives")


if __name__ == "__main__":
    main()
