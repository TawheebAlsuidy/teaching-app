#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Threaded offline Sheikh Al-Husary audio downloader for all verified Quran citations across Eiman, Hadith, Fikh."""
import concurrent.futures
import os
import shutil
import time
import urllib.request

BASE = "/media/tawheeb/New Volume3/ذاكر/teaching-app"
AUDIO_PRIMARY = f"{BASE}/assets/curriculum/grade12/quran/audio"
AUDIO_MIRRORS = [
    f"{BASE}/thaker-android-src/assets/curriculum/grade12/quran/audio",
    f"{BASE}/thaker-android-src/assets/assets/curriculum/grade12/quran/audio",
]


def fetch_one(item):
    surah, ayah = item
    fn = f"{surah:03d}{ayah:03d}.mp3"
    dst = os.path.join(AUDIO_PRIMARY, fn)
    if not os.path.exists(dst) or os.path.getsize(dst) < 1024:
        urls = [
            f"https://mirrors.quranicaudio.com/everyayah/Husary_64kbps/{fn}",
            f"https://mirrors.quranicaudio.com/everyayah/Husary_Muallim_128kbps/{fn}",
        ]
        data = None
        last_err = None
        for url in urls:
            for attempt in range(4):
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req, timeout=20) as r:
                        data = r.read()
                    break
                except Exception as e:
                    last_err = e
                    time.sleep(1.0 * (attempt + 1))
            if data:
                break
        if not data or not (data[:3] == b"ID3" or (data[0] == 0xFF and (data[1] & 0xE0) == 0xE0)):
            raise RuntimeError(f"Failed downloading valid MP3 for {surah}:{ayah}: {last_err}")
        with open(dst, "wb") as f:
            f.write(data)
    for m in AUDIO_MIRRORS:
        mpath = os.path.join(m, fn)
        if not os.path.exists(mpath) or os.path.getsize(mpath) != os.path.getsize(dst):
            shutil.copy2(dst, mpath)
    return fn, os.path.getsize(dst)


def main():
    for d in [AUDIO_PRIMARY] + AUDIO_MIRRORS:
        os.makedirs(d, exist_ok=True)
    with open("/tmp/islamic_extracts/needed_verses.txt") as f:
        pairs = [tuple(map(int, line.strip().split(":"))) for line in f if ":" in line]
    done_bytes = 0
    done_cnt = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for fn, sz in ex.map(fetch_one, pairs):
            done_cnt += 1
            done_bytes += sz
            if done_cnt % 60 == 0 or done_cnt == len(pairs):
                print(f"[*] {done_cnt}/{len(pairs)} Husary MP3s verified ({done_bytes/(1024*1024):.1f} MB)")
    print(f"[✓] All {done_cnt} offline Husary MP3s synced across primary and Android dirs.")


if __name__ == "__main__":
    main()
