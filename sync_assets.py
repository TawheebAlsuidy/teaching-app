#!/usr/bin/env python3
"""
Sync curriculum data, HTML books, and assets to Android assets directory.
Enforces the Single Source of Truth architecture (P0-D).
"""
import os
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_DATA = os.path.join(ROOT, "data", "curriculum")
DST_DATA = os.path.join(ROOT, "thaker-android-src", "assets", "data", "curriculum")

def sync():
    print(f"[*] Syncing curriculum data: {SRC_DATA} -> {DST_DATA}")
    for root, dirs, files in os.walk(SRC_DATA):
        rel = os.path.relpath(root, SRC_DATA)
        target_dir = os.path.join(DST_DATA, rel)
        os.makedirs(target_dir, exist_ok=True)
        for f in files:
            s_file = os.path.join(root, f)
            d_file = os.path.join(target_dir, f)
            shutil.copy2(s_file, d_file)

    # Sync interactive HTML books to android assets
    books = [
        "chemistry-12th-book.html",
        "physics-12th-book.html",
        "biology-12th-book.html",
        "math-12th-book.html",
        "arabic-literature-12th-book.html",
        "arabic-reading-12th-book.html",
        "arabic-grammar-12th-book.html",
        "quran-12th-book.html",
        "iman-12th-book.html",
        "hadith-12th-book.html",
        "fikh-12th-book.html",
        "sirah-12th-book.html",
        "chem-lab-book.html",
        "physics-12th-lab.html",
        "biology-12th-lab.html",
        "math-12th-lab.html",
    ]
    assets_dir = os.path.join(ROOT, "thaker-android-src", "assets")
    os.makedirs(assets_dir, exist_ok=True)

    src_fonts = os.path.join(ROOT, "engine", "vendor", "fonts")
    if os.path.exists(src_fonts):
        for rel_font_dir in [
            os.path.join(assets_dir, "engine", "vendor", "fonts"),
            os.path.join(assets_dir, "assets", "engine", "vendor", "fonts"),
        ]:
            shutil.copytree(src_fonts, rel_font_dir, dirs_exist_ok=True)

    src_noto = os.path.join(ROOT, "engine", "vendor", "noto")
    if os.path.exists(src_noto):
        shutil.copytree(src_noto, os.path.join(assets_dir, "fonts"), dirs_exist_ok=True)
        print("[✓] Mirrored Noto Arabic TTF fonts to assets/fonts.")

    for b in books:
        src_book = os.path.join(ROOT, b)
        if os.path.exists(src_book):
            shutil.copy2(src_book, os.path.join(assets_dir, b))
            print(f"[✓] Mirrored {b} to Android assets.")
        else:
            print(f"[!] Warning: {src_book} not found.")

    print("[✓] Sync completed successfully.")

if __name__ == "__main__":
    sync()
