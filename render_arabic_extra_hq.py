#!/usr/bin/env python3
import os
import re
import shutil
import subprocess
import sys
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

BOOKS = {
    "reading": {
        "source": os.path.join(BASE_DIR, "المنهج", "ثالث ثانوي", "القراءة-ثالث-ثانوي.pdf"),
        "out": os.path.join(BASE_DIR, "assets", "curriculum", "grade12", "arabic_reading", "pages"),
        "start": 7,
        "end": 115,
        "mirrors": [
            os.path.join(BASE_DIR, "thaker-android-src", "assets", "curriculum", "grade12", "arabic_reading"),
            os.path.join(BASE_DIR, "thaker-android-src", "assets", "assets", "curriculum", "grade12", "arabic_reading"),
        ],
    },
    "grammar": {
        "source": os.path.join(BASE_DIR, "المنهج", "ثالث ثانوي", "النحووالصرف3ث (1).pdf"),
        "out": os.path.join(BASE_DIR, "assets", "curriculum", "grade12", "arabic_grammar", "pages"),
        "start": 4,
        "end": 206,
        "mirrors": [
            os.path.join(BASE_DIR, "thaker-android-src", "assets", "curriculum", "grade12", "arabic_grammar"),
            os.path.join(BASE_DIR, "thaker-android-src", "assets", "assets", "curriculum", "grade12", "arabic_grammar"),
        ],
    },
}


def render_pass(source, start, end, dpi, quality, tmp_dir):
    os.makedirs(tmp_dir, exist_ok=True)
    for batch_start in range(start, end + 1, 50):
        batch_end = min(end, batch_start + 49)
        subprocess.run([
            "pdftoppm", "-jpeg", "-jpegopt", f"quality={quality}",
            "-r", str(dpi), "-f", str(batch_start), "-l", str(batch_end),
            source, f"{tmp_dir}/p"
        ], check=True)


def collect_pages(tmp_dir):
    pages = {}
    for name in os.listdir(tmp_dir):
        match = re.fullmatch(r"p-(\d+)\.jpg", name)
        if match:
            pages[int(match.group(1))] = os.path.join(tmp_dir, name)
    return pages


def mirror_file(src, rel_path, mirrors):
    for base in mirrors:
        dst = os.path.join(base, rel_path)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)


def build(name, config):
    t0 = time.time()
    os.makedirs(config["out"], exist_ok=True)
    tmp_full = f"/tmp/render_{name}_full"
    tmp_opt = f"/tmp/render_{name}_opt"
    shutil.rmtree(tmp_full, ignore_errors=True)
    shutil.rmtree(tmp_opt, ignore_errors=True)
    render_pass(config["source"], config["start"], config["end"], 200, 82, tmp_full)
    render_pass(config["source"], config["start"], config["end"], 150, 78, tmp_opt)
    full_pages = collect_pages(tmp_full)
    opt_pages = collect_pages(tmp_opt)
    written = []
    for pdf_page in sorted(set(full_pages) | set(opt_pages)):
        if not (config["start"] <= pdf_page <= config["end"]):
            continue
        full_dst = os.path.join(config["out"], f"page_{pdf_page:03d}.jpg")
        opt_dst = os.path.join(config["out"], f"page_{pdf_page:03d}_opt.jpg")
        if pdf_page in full_pages:
            shutil.copy2(full_pages[pdf_page], full_dst)
            mirror_file(full_dst, f"pages/{os.path.basename(full_dst)}", config["mirrors"])
            written.append(full_dst)
        if pdf_page in opt_pages:
            shutil.copy2(opt_pages[pdf_page], opt_dst)
            mirror_file(opt_dst, f"pages/{os.path.basename(opt_dst)}", config["mirrors"])
            written.append(opt_dst)
    shutil.rmtree(tmp_full, ignore_errors=True)
    shutil.rmtree(tmp_opt, ignore_errors=True)
    total_mb = sum(os.path.getsize(p) for p in written) / (1024 * 1024)
    print(f"[✓] {name}: {len(written)} images ({total_mb:.1f} MB) in {time.time()-t0:.1f}s.")


if __name__ == "__main__":
    names = sys.argv[1:] or list(BOOKS)
    for name in names:
        build(name, BOOKS[name])
