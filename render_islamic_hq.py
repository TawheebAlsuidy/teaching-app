#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""High-Resolution Page Renderer for Grade 12 Islamic Education Books (Eiman, Hadith, Fikh)."""
import os
import shutil
import subprocess
import time

BASE_DIR = "/media/tawheeb/New Volume3/ذاكر/teaching-app"

BOOKS = [
    {
        "key": "iman",
        "title": "الإيمان",
        "pdf": os.path.join(BASE_DIR, "المنهج/ثالث ثانوي/al_eiman_12th.pdf"),
        "start_pdf": 4,
        "end_pdf": 82,
        "offset_desc": "book_page = pdf_page - 2 (Book 2..80)",
    },
    {
        "key": "hadith",
        "title": "الحديث والتهذيب",
        "pdf": os.path.join(BASE_DIR, "المنهج/ثالث ثانوي/al_hadith_fikh_12th (2).pdf"),
        "start_pdf": 4,
        "end_pdf": 71,
        "offset_desc": "book_page = pdf_page (Book 4..71)",
    },
    {
        "key": "fikh",
        "title": "الفقه",
        "pdf": os.path.join(BASE_DIR, "المنهج/ثالث ثانوي/fikh_12th.pdf"),
        "start_pdf": 4,
        "end_pdf": 75,
        "offset_desc": "book_page = pdf_page (Book 4..75)",
    },
    {
        "key": "sirah",
        "title": "السيرة النبوية",
        "pdf": os.path.join(BASE_DIR, "المنهج/ثالث ثانوي/al_sira_12th (2).pdf"),
        "start_pdf": 5,
        "end_pdf": 90,
        "offset_desc": "book_page = pdf_page (Book 5..90)",
    },
]


def _render_pass(pdf_path, start_pdf, end_pdf, dpi, quality, tmp_dir):
    os.makedirs(tmp_dir, exist_ok=True)
    for start in range(start_pdf, end_pdf + 1, 45):
        end = min(end_pdf, start + 44)
        subprocess.run([
            "pdftoppm", "-jpeg", "-jpegopt", f"quality={quality}",
            "-r", str(dpi),
            "-f", str(start), "-l", str(end),
            pdf_path,
            f"{tmp_dir}/p"
        ], check=True)


def render_book(spec):
    t0 = time.time()
    key = spec["key"]
    out_dirs = [
        f"{BASE_DIR}/assets/curriculum/grade12/{key}/pages",
        f"{BASE_DIR}/thaker-android-src/assets/curriculum/grade12/{key}/pages",
        f"{BASE_DIR}/thaker-android-src/assets/assets/curriculum/grade12/{key}/pages",
    ]
    primary = out_dirs[0]
    os.makedirs(primary, exist_ok=True)

    tmp_full = f"/tmp/render_{key}_200"
    tmp_opt = f"/tmp/render_{key}_150"
    shutil.rmtree(tmp_full, ignore_errors=True)
    shutil.rmtree(tmp_opt, ignore_errors=True)

    print(f"[*] Rendering {key} ({spec['title']}): {spec['offset_desc']}...")
    _render_pass(spec["pdf"], spec["start_pdf"], spec["end_pdf"], 200, 82, tmp_full)
    _render_pass(spec["pdf"], spec["start_pdf"], spec["end_pdf"], 150, 78, tmp_opt)

    for fn in sorted(os.listdir(tmp_full)):
        if fn.endswith(".jpg"):
            pnum = int(fn.replace("p-", "").replace(".jpg", ""))
            shutil.copy2(os.path.join(tmp_full, fn), os.path.join(primary, f"page_{pnum:03d}.jpg"))

    for fn in sorted(os.listdir(tmp_opt)):
        if fn.endswith(".jpg"):
            pnum = int(fn.replace("p-", "").replace(".jpg", ""))
            shutil.copy2(os.path.join(tmp_opt, fn), os.path.join(primary, f"page_{pnum:03d}_opt.jpg"))

    files = [f for f in os.listdir(primary) if f.endswith(".jpg")]
    for mdir in out_dirs[1:]:
        os.makedirs(mdir, exist_ok=True)
        for fn in files:
            shutil.copy2(os.path.join(primary, fn), os.path.join(mdir, fn))

    shutil.rmtree(tmp_full, ignore_errors=True)
    shutil.rmtree(tmp_opt, ignore_errors=True)
    mb = sum(os.path.getsize(os.path.join(primary, fn)) for fn in files) / (1024 * 1024)
    print(f"[✓] {key}: {len(files)} images ({mb:.1f} MB) in {time.time() - t0:.1f}s")


def main():
    for spec in BOOKS:
        render_book(spec)


if __name__ == "__main__":
    main()
