#!/usr/bin/env python3
"""
V2/V3 Flagship High-DPI Artwork, 3D Book Covers & Launcher Icons for Thaker (ذاكر)
Zero external browser/CDN runtime dependencies (pure Pillow + Noto Arabic TTFs).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, features

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))


def _find_font(filename):
    candidates = [
        os.path.join(ROOT_DIR, "engine", "vendor", "noto", filename),
        os.path.join(ROOT_DIR, "thaker-android-src", "assets", "fonts", filename),
        f"/usr/share/fonts/truetype/noto/{filename}",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


def _load_arabic_font(size, bold=True):
    name = "NotoKufiArabic-Bold.ttf" if bold else "NotoSansArabic-Medium.ttf"
    path = _find_font(name) or _find_font("NotoKufiArabic-SemiBold.ttf")
    if path and features.check("raqm"):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            return None
    return None


def _draw_ar_text(draw, xy, text, font, fill, anchor="mm"):
    if font is None or not text:
        return
    try:
        draw.text(xy, text, font=font, fill=fill, anchor=anchor, direction="rtl")
    except Exception:
        pass


def _antialias_save(img, out_path, target_size):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    if img.size != target_size:
        img = img.resize(target_size, Image.Resampling.LANCZOS)
    img.save(out_path, "PNG")


def _draw_rounded_rect(draw, xy, radius, fill, outline=None, width=0):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def _vertical_gradient(size, top_rgb, bot_rgb):
    w, h = size
    strip = Image.new("RGB", (1, h))
    pix = strip.load()
    for y in range(h):
        t = y / float(max(1, h - 1))
        pix[0, y] = tuple(int(top_rgb[i] + (bot_rgb[i] - top_rgb[i]) * t) for i in range(3))
    return strip.resize((w, h), Image.Resampling.BILINEAR).convert("RGBA")


def _diagonal_gradient(size, c1, c2):
    w, h = size
    grad = Image.new("RGBA", (w, h))
    pix = grad.load()
    denom = float(max(1, w + h - 2))
    for y in range(h):
        for x in range(w):
            t = (x + y) / denom
            pix[x, y] = (
                int(c1[0] + (c2[0] - c1[0]) * t),
                int(c1[1] + (c2[1] - c1[1]) * t),
                int(c1[2] + (c2[2] - c1[2]) * t),
                255,
            )
    return grad


def _rounded_mask(size, radius):
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255)
    return mask


def _alpha_layer(canvas, draw_fn):
    """Draws onto an isolated transparent RGBA layer and Porter-Duff alpha composites it onto canvas."""
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(layer, "RGBA"))
    return Image.alpha_composite(canvas, layer)


def _add_soft_shadow(canvas, xy, radius, blur_r, alpha=75, color=(6, 40, 28)):
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(xy, radius=radius, fill=color + (alpha,))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur_r))
    return Image.alpha_composite(canvas, shadow)


def _draw_sparkle(draw, sx, sy, sr, fill=(251, 191, 36, 255)):
    draw.polygon(
        [(sx, sy - sr), (sx + sr * 0.30, sy - sr * 0.30), (sx + sr, sy),
         (sx + sr * 0.30, sy + sr * 0.30), (sx, sy + sr),
         (sx - sr * 0.30, sy + sr * 0.30), (sx - sr, sy),
         (sx - sr * 0.30, sy - sr * 0.30)],
        fill=fill,
    )


def _draw_open_book_sun(canvas, s, book_color=(5, 150, 105, 255), sun_color=(245, 158, 11, 255)):
    """Draws luminous rising golden sun + rays above a dimensional open book with clean alpha compositing."""
    cx, cy = s * 0.5, s * 0.53
    sun_cy = cy - s * 0.085

    def _draw_beams_and_aura(d):
        beam_color = (16, 185, 129, 58)
        for deg in range(-72, 76, 24):
            rad = math.radians(deg - 90)
            x1 = cx + math.cos(rad) * (s * 0.145)
            y1 = sun_cy + math.sin(rad) * (s * 0.145)
            x2 = cx + math.cos(rad) * (s * 0.355)
            y2 = sun_cy + math.sin(rad) * (s * 0.355)
            d.line([(x1, y1), (x2, y2)], fill=beam_color, width=max(2, int(s * 0.026)))
        aura_r = s * 0.185
        d.ellipse([cx - aura_r, sun_cy - aura_r, cx + aura_r, sun_cy + aura_r], fill=(251, 191, 36, 56))

    canvas = _alpha_layer(canvas, _draw_beams_and_aura)

    def _draw_solid_sun_book(draw):
        sun_r = s * 0.142
        draw.ellipse([cx - sun_r, sun_cy - sun_r, cx + sun_r, sun_cy + sun_r], fill=sun_color)
        inner_r = sun_r * 0.68
        draw.ellipse([cx - inner_r, sun_cy - inner_r, cx + inner_r, sun_cy + inner_r], fill=(253, 224, 71, 255))

        top_y = cy - s * 0.04
        bot_y = cy + s * 0.245
        mid_top_y = cy + s * 0.022
        mid_bot_y = cy + s * 0.285

        left_poly = [
            (cx - s * 0.02, mid_top_y),
            (cx - s * 0.305, top_y),
            (cx - s * 0.305, bot_y),
            (cx - s * 0.02, mid_bot_y),
        ]
        right_poly = [
            (cx + s * 0.02, mid_top_y),
            (cx + s * 0.305, top_y),
            (cx + s * 0.305, bot_y),
            (cx + s * 0.02, mid_bot_y),
        ]
        draw.polygon(left_poly, fill=book_color)
        draw.polygon(right_poly, fill=(4, 114, 82, 255))

        line_col = (220, 252, 231, 240)
        lw = max(2, int(s * 0.017))
        for idx in range(3):
            frac = 0.25 + idx * 0.22
            ly1 = top_y + (bot_y - top_y) * frac
            ly2 = mid_top_y + (mid_bot_y - mid_top_y) * frac
            draw.line([(cx - s * 0.235, ly1), (cx - s * 0.068, ly2)], fill=line_col, width=lw)
            draw.line([(cx + s * 0.068, ly2), (cx + s * 0.235, ly1)], fill=line_col, width=lw)

        draw.line(
            [(cx - s * 0.315, bot_y + s * 0.024), (cx, mid_bot_y + s * 0.046), (cx + s * 0.315, bot_y + s * 0.024)],
            fill=(6, 78, 59, 255),
            width=max(3, int(s * 0.028)),
        )

    return _alpha_layer(canvas, _draw_solid_sun_book)


def generate_v2_icons(res_dir):
    """Generates crisp supersampled launcher mipmaps."""
    densities = {
        "mipmap-mdpi": 48,
        "mipmap-hdpi": 72,
        "mipmap-xhdpi": 96,
        "mipmap-xxhdpi": 144,
        "mipmap-xxxhdpi": 192,
    }
    base_sz = 768
    bg = _diagonal_gradient((base_sz, base_sz), (16, 185, 129), (4, 96, 70))
    orb = Image.new("RGBA", (base_sz, base_sz), (0, 0, 0, 0))
    ImageDraw.Draw(orb).ellipse([base_sz * 0.45, -base_sz * 0.15, base_sz * 1.15, base_sz * 0.55], fill=(167, 243, 208, 55))
    bg = Image.alpha_composite(bg, orb.filter(ImageFilter.GaussianBlur(28)))

    sq_mask = _rounded_mask((base_sz - 36, base_sz - 36), 156)
    master = Image.new("RGBA", (base_sz, base_sz), (0, 0, 0, 0))
    master.paste(bg.crop((18, 18, base_sz - 18, base_sz - 18)), (18, 18), sq_mask)

    pad = 104
    master = _add_soft_shadow(master, [pad, pad + 10, base_sz - pad, base_sz - pad + 10], 124, 18, alpha=95)
    d = ImageDraw.Draw(master)
    _draw_rounded_rect(d, [pad, pad, base_sz - pad, base_sz - pad], 124, fill=(255, 255, 255, 255))

    card_img = Image.new("RGBA", (base_sz, base_sz), (0, 0, 0, 0))
    card_img = _draw_open_book_sun(card_img, base_sz)
    _draw_sparkle(ImageDraw.Draw(card_img), base_sz * 0.72, base_sz * 0.28, base_sz * 0.028)
    master = Image.alpha_composite(master, card_img)

    round_master = Image.new("RGBA", (base_sz, base_sz), (0, 0, 0, 0))
    rd_mask = Image.new("L", (base_sz - 36, base_sz - 36), 0)
    ImageDraw.Draw(rd_mask).ellipse([0, 0, base_sz - 37, base_sz - 37], fill=255)
    round_master.paste(bg.crop((18, 18, base_sz - 18, base_sz - 18)), (18, 18), rd_mask)
    r_pad = 114
    round_master = _add_soft_shadow(round_master, [r_pad, r_pad + 8, base_sz - r_pad, base_sz - r_pad + 8], 116, 16, alpha=90)
    _draw_rounded_rect(ImageDraw.Draw(round_master), [r_pad, r_pad, base_sz - r_pad, base_sz - r_pad], 116, fill=(255, 255, 255, 255))
    round_master = Image.alpha_composite(round_master, card_img)

    for folder, px in densities.items():
        _antialias_save(master, f"{res_dir}/{folder}/ic_launcher.png", (px, px))
        _antialias_save(round_master, f"{res_dir}/{folder}/ic_launcher_round.png", (px, px))


def _make_splash_logo_card(out_path):
    s = 960
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    halo = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse([s * 0.08, s * 0.08, s * 0.92, s * 0.92], fill=(52, 211, 153, 55))
    img = Image.alpha_composite(img, halo.filter(ImageFilter.GaussianBlur(42)))
    img = _add_soft_shadow(img, [88, 98, s - 88, s - 68], 200, 26, alpha=110, color=(2, 44, 34))

    def _draw_card(d):
        _draw_rounded_rect(d, [88, 82, s - 88, s - 88], 200, fill=(255, 255, 255, 255), outline=(209, 250, 229, 255), width=6)

    img = _alpha_layer(img, _draw_card)
    img = _draw_open_book_sun(img, s)
    img = _alpha_layer(img, lambda d: (
        _draw_sparkle(d, s * 0.76, s * 0.25, 24),
        _draw_sparkle(d, s * 0.24, s * 0.30, 17, fill=(52, 211, 153, 255)),
    ))
    _antialias_save(img, out_path, (360, 360))


def _make_splash_rays(out_path):
    s = 960
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    cx, cy = s // 2, int(s * 0.38)

    # Radial soft glow
    glow = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([cx - 320, cy - 320, cx + 320, cy + 320], fill=(16, 185, 129, 44))
    gd.ellipse([cx - 190, cy - 190, cx + 190, cy + 190], fill=(52, 211, 153, 52))
    img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(40)))

    # Feathered sunbeams
    rays = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rays)
    for i in range(20):
        a0 = math.radians(i * 18)
        a1 = math.radians(i * 18 + 8)
        r = s * 0.85
        pts = [(cx, cy), (cx + math.cos(a0) * r, cy + math.sin(a0) * r), (cx + math.cos(a1) * r, cy + math.sin(a1) * r)]
        rd.polygon(pts, fill=(255, 255, 255, 16))
    img = Image.alpha_composite(img, rays.filter(ImageFilter.GaussianBlur(6)))

    # Subtle 8-point geometric Islamic star rings in faint mint
    d = ImageDraw.Draw(img, "RGBA")
    for radius, rot in [(270, 0), (270, 45), (360, 22.5)]:
        pts = []
        for k in range(4):
            ang = math.radians(rot + k * 90)
            pts.append((cx + math.cos(ang) * radius, cy + math.sin(ang) * radius))
        d.polygon(pts, outline=(167, 243, 208, 28), width=3)
    d.ellipse([cx - 210, cy - 210, cx + 210, cy + 210], outline=(251, 191, 36, 36), width=3)
    _antialias_save(img, out_path, (640, 640))


def _make_mini_book_preview(out_path):
    w, h = 420, 510
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    img = _add_soft_shadow(img, [20, 28, w - 20, h - 14], 44, 16, alpha=70)
    def _base(d):
        _draw_rounded_rect(d, [18, 16, w - 18, h - 22], 42, fill=(209, 250, 229, 255))
        _draw_rounded_rect(d, [42, 38, w - 42, h - 44], 30, fill=(255, 255, 255, 255), outline=(167, 243, 208, 255), width=5)
        _draw_rounded_rect(d, [70, 76, w - 70, 126], 14, fill=(5, 150, 105, 255))
        for y in [158, 190]:
            _draw_rounded_rect(d, [74, y, w - 74, y + 18], 9, fill=(203, 213, 225, 255))
        _draw_rounded_rect(d, [70, 238, w - 70, 398], 24, fill=(236, 253, 245, 255), outline=(110, 231, 183, 255), width=4)
    img = _alpha_layer(img, _base)
    img = _alpha_layer(img, lambda d: d.ellipse([162, 274, 258, 370], fill=(16, 185, 129, 95), outline=(5, 150, 105, 255), width=6))
    img = _alpha_layer(img, lambda d: (
        d.ellipse([234, 258, 278, 302], fill=(245, 158, 11, 255), outline=(255, 255, 255, 255), width=6),
        _draw_rounded_rect(d, [140, 422, w - 140, 440], 9, fill=(148, 163, 184, 255)),
    ))
    _antialias_save(img, out_path, (210, 255))


def _make_avatar_student(out_path):
    s = 480
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    bg = _diagonal_gradient((s, s), (16, 185, 129), (4, 120, 87))
    mask = _rounded_mask((s - 24, s - 24), 108)
    img.paste(bg.crop((12, 12, s - 12, s - 12)), (12, 12), mask)
    img = _alpha_layer(img, lambda d: _draw_rounded_rect(d, [12, 12, s - 12, s - 12], 108, fill=None, outline=(255, 255, 255, 175), width=8))
    def _person(d):
        d.ellipse([172, 146, 308, 282], fill=(255, 255, 255, 245))
        d.chord([104, 294, 376, 468], start=180, end=360, fill=(255, 255, 255, 245))
        d.polygon([(240, 74), (350, 120), (240, 166), (130, 120)], fill=(251, 191, 36, 255))
        d.polygon([(185, 145), (240, 168), (295, 145), (295, 172), (240, 188), (185, 172)], fill=(217, 119, 6, 255))
        d.line([(340, 122), (340, 184)], fill=(245, 158, 11, 255), width=10)
        d.ellipse([326, 178, 354, 206], fill=(253, 224, 71, 255))
    img = _alpha_layer(img, _person)
    _antialias_save(img, out_path, (192, 192))


def _make_hero_study_illustration(out_path):
    """Generates a glossy 3D-inspired lab flask + atom + floating spheres artwork matching the prototype."""
    s = 720
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))

    # Ambient emerald glow & mint splash blobs
    glow = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow, "RGBA")
    gd.ellipse([90, 90, 610, 610], fill=(167, 243, 208, 95))
    gd.ellipse([170, 160, 540, 530], fill=(52, 211, 153, 75))
    img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(48)))

    # Floor pedestal ellipse with shadow
    img = _add_soft_shadow(img, [150, 540, 570, 625], 45, 18, alpha=95, color=(4, 120, 87))
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([155, 536, 565, 614], fill=(16, 185, 129, 255), outline=(167, 243, 208, 255), width=6)
    d.ellipse([175, 546, 545, 598], fill=(52, 211, 153, 255))

    # Atom orbit behind top-left of flask
    atom_cx, atom_cy = 175, 220
    atom_layer = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ad = ImageDraw.Draw(atom_layer, "RGBA")
    ad.ellipse([atom_cx - 22, atom_cy - 22, atom_cx + 22, atom_cy + 22], fill=(16, 185, 129, 255), outline=(255, 255, 255, 220), width=5)
    for ang_deg in (0, 60, 120):
        ring = Image.new("RGBA", (260, 260), (0, 0, 0, 0))
        ImageDraw.Draw(ring, "RGBA").ellipse([20, 82, 240, 178], outline=(5, 150, 105, 195), width=8)
        ring = ring.rotate(ang_deg, resample=Image.Resampling.BICUBIC)
        atom_layer.alpha_composite(ring, (atom_cx - 130, atom_cy - 130))
    img = Image.alpha_composite(img, atom_layer)

    # Glass Erlenmeyer Flask body
    d = ImageDraw.Draw(img, "RGBA")
    neck_l, neck_r = 308, 412
    neck_top, shoulder_y = 148, 275
    base_l, base_r, base_y = 192, 528, 560

    flask_poly = [
        (neck_l, neck_top), (neck_r, neck_top),
        (neck_r, shoulder_y), (base_r, base_y - 26),
        (base_r - 22, base_y), (base_l + 22, base_y),
        (base_l, base_y - 26), (neck_l, shoulder_y),
    ]
    d.polygon(flask_poly, fill=(236, 253, 245, 215), outline=(110, 231, 183, 255))
    d.line(flask_poly + [flask_poly[0]], fill=(16, 185, 129, 220), width=7)

    # Luminous emerald liquid inside lower half of flask
    liq_top_y = 390
    liq_poly = [
        (256, liq_top_y), (464, liq_top_y),
        (base_r - 10, base_y - 24), (base_r - 28, base_y - 6),
        (base_l + 28, base_y - 6), (base_l + 10, base_y - 24),
    ]
    d.polygon(liq_poly, fill=(16, 185, 129, 240))
    # Darker bottom depth + meniscus highlight
    d.polygon([
        (225, 470), (495, 470),
        (base_r - 12, base_y - 24), (base_r - 28, base_y - 6),
        (base_l + 28, base_y - 6), (base_l + 12, base_y - 24),
    ], fill=(4, 120, 87, 235))
    d.ellipse([256, liq_top_y - 16, 464, liq_top_y + 18], fill=(110, 231, 183, 235))

    # Flask lip rim
    _draw_rounded_rect(d, [288, 126, 432, 160], 17, fill=(209, 250, 229, 255), outline=(16, 185, 129, 255), width=6)

    # Specular glass highlight streak on left
    d.line([(326, 175), (326, 275), (230, 505)], fill=(255, 255, 255, 195), width=12)

    # Rising glowing bubbles inside + floating spheres around flask
    bubbles = [(335, 485, 16), (395, 450, 20), (355, 412, 12), (428, 508, 13), (360, 325, 11), (376, 240, 9)]
    for bx, by, br in bubbles:
        d.ellipse([bx - br, by - br, bx + br, by + br], fill=(254, 249, 195, 220), outline=(255, 255, 255, 255), width=3)

    for sx, sy, sr, col in [
        (560, 240, 22, (16, 185, 129, 220)),
        (595, 345, 14, (52, 211, 153, 220)),
        (135, 405, 16, (56, 189, 248, 220)),
    ]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=col)
        d.ellipse([sx - sr * 0.5, sy - sr * 0.55, sx - sr * 0.1, sy - sr * 0.15], fill=(255, 255, 255, 210))

    _draw_sparkle(d, 520, 150, 22)
    _draw_sparkle(d, 155, 325, 15, fill=(16, 185, 129, 255))
    _antialias_save(img, out_path, (360, 360))


def _make_empty_bookmarks_illus(out_path):
    w, h = 640, 520
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(glow, "RGBA").ellipse([120, 60, 520, 460], fill=(209, 250, 229, 145))
    img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(30)))
    img = _add_soft_shadow(img, [145, 135, 495, 415], 44, 18, alpha=70)
    d = ImageDraw.Draw(img, "RGBA")
    _draw_rounded_rect(d, [145, 120, 495, 400], 44, fill=(255, 255, 255, 255), outline=(167, 243, 208, 255), width=6)
    # Gold bookmark ribbon
    d.polygon([(385, 120), (445, 120), (445, 275), (415, 245), (385, 275)], fill=(245, 158, 11, 255))
    for y in (190, 232, 274):
        _draw_rounded_rect(d, [190, y, 345, y + 18], 9, fill=(209, 250, 229, 255))
    _draw_rounded_rect(d, [190, 316, 445, 346], 15, fill=(16, 185, 129, 220))
    _draw_sparkle(d, 125, 150, 22)
    _draw_sparkle(d, 515, 340, 18, fill=(16, 185, 129, 255))
    _antialias_save(img, out_path, (320, 260))


def _draw_cover_emblem(canvas, cx, cy, r, kind):
    """Draws crisp frosted + gold geometric subject emblem onto canvas via proper alpha compositing."""
    white = (255, 255, 255, 245)
    soft = (255, 255, 255, 48)
    gold = (253, 224, 71, 255)
    amber = (245, 158, 11, 255)

    # Frosted emblem halo circle
    canvas = _alpha_layer(canvas, lambda d: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 34), outline=(255, 255, 255, 130), width=4))
    canvas = _alpha_layer(canvas, lambda d: d.ellipse([cx - r * 0.84, cy - r * 0.84, cx + r * 0.84, cy + r * 0.84], fill=(255, 255, 255, 24)))

    if kind == "chem":
        pts = [(cx + math.cos(math.radians(i * 60)) * r * 0.56, cy + math.sin(math.radians(i * 60)) * r * 0.56) for i in range(6)]
        canvas = _alpha_layer(canvas, lambda d: d.polygon(pts, fill=soft))
        def _strokes(d):
            d.line(pts + [pts[0]], fill=white, width=8)
            d.ellipse([cx - r * 0.28, cy - r * 0.28, cx + r * 0.28, cy + r * 0.28], outline=gold, width=7)
            d.ellipse([cx + r * 0.34, cy - r * 0.56, cx + r * 0.54, cy - r * 0.36], fill=gold)
        canvas = _alpha_layer(canvas, _strokes)

    elif kind == "physics":
        box_sz = int(r * 1.7)
        for ang in (-35, 35, 90):
            def _make_orbit(deg=ang):
                ring = Image.new("RGBA", (box_sz, box_sz), (0, 0, 0, 0))
                ImageDraw.Draw(ring, "RGBA").ellipse(
                    [box_sz * 0.08, box_sz * 0.32, box_sz * 0.92, box_sz * 0.68],
                    outline=(255, 255, 255, 230),
                    width=7,
                )
                return ring.rotate(deg, resample=Image.Resampling.BICUBIC)
            orbit_layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
            orbit_layer.alpha_composite(_make_orbit(), (int(cx - box_sz // 2), int(cy - box_sz // 2)))
            canvas = Image.alpha_composite(canvas, orbit_layer)
        def _nuclei(d):
            d.ellipse([cx - r * 0.17, cy - r * 0.17, cx + r * 0.17, cy + r * 0.17], fill=gold, outline=white, width=4)
            d.ellipse([cx + r * 0.38, cy - r * 0.42, cx + r * 0.56, cy - r * 0.24], fill=gold)
            d.ellipse([cx - r * 0.54, cy + r * 0.22, cx - r * 0.38, cy + r * 0.38], fill=(167, 243, 208, 255))
        canvas = _alpha_layer(canvas, _nuclei)

    elif kind == "bio":
        canvas = _alpha_layer(canvas, lambda d: d.chord([cx - r * 0.54, cy - r * 0.54, cx + r * 0.54, cy + r * 0.54], start=210, end=30, fill=soft, outline=white, width=7))
        canvas = _alpha_layer(canvas, lambda d: d.chord([cx - r * 0.54, cy - r * 0.54, cx + r * 0.54, cy + r * 0.54], start=30, end=210, fill=(255, 255, 255, 82), outline=white, width=7))
        def _mid(d):
            d.line([(cx - r * 0.38, cy + r * 0.38), (cx + r * 0.38, cy - r * 0.38)], fill=gold, width=9)
            d.ellipse([cx - r * 0.14, cy - r * 0.14, cx + r * 0.14, cy + r * 0.14], fill=(255, 255, 255, 235), outline=amber, width=5)
        canvas = _alpha_layer(canvas, _mid)

    elif kind in ("math", "math12"):
        tri = [(cx - r * 0.48, cy + r * 0.44), (cx + r * 0.50, cy + r * 0.44), (cx - r * 0.48, cy - r * 0.50)]
        canvas = _alpha_layer(canvas, lambda d: d.polygon(tri, fill=soft))
        canvas = _alpha_layer(canvas, lambda d: d.polygon([(cx - r * 0.30, cy + r * 0.26), (cx + r * 0.08, cy + r * 0.26), (cx - r * 0.30, cy - r * 0.12)], fill=(0, 0, 0, 52)))
        def _strokes(d):
            d.line(tri + [tri[0]], fill=white, width=8)
            d.ellipse([cx + r * 0.08, cy - r * 0.48, cx + r * 0.46, cy - r * 0.10], outline=gold, width=8)
            d.ellipse([cx + r * 0.22, cy - r * 0.34, cx + r * 0.32, cy - r * 0.24], fill=gold)
        canvas = _alpha_layer(canvas, _strokes)

    elif kind == "science":
        flask_pts = [(cx - r * 0.16, cy - r * 0.50), (cx + r * 0.16, cy - r * 0.50), (cx + r * 0.48, cy + r * 0.46), (cx - r * 0.48, cy + r * 0.46)]
        canvas = _alpha_layer(canvas, lambda d: d.polygon(flask_pts, fill=soft))
        liq_pts = [(cx - r * 0.28, cy + r * 0.02), (cx + r * 0.28, cy + r * 0.02), (cx + r * 0.46, cy + r * 0.44), (cx - r * 0.46, cy + r * 0.44)]
        canvas = _alpha_layer(canvas, lambda d: d.polygon(liq_pts, fill=(167, 243, 208, 130)))
        def _strokes(d):
            d.line([(cx - r * 0.22, cy - r * 0.52), (cx + r * 0.22, cy - r * 0.52)], fill=white, width=9)
            d.line(flask_pts + [flask_pts[0]], fill=white, width=8)
            d.ellipse([cx - r * 0.14, cy + r * 0.14, cx + r * 0.04, cy + r * 0.32], fill=gold)
            d.ellipse([cx + r * 0.08, cy - r * 0.04, cx + r * 0.22, cy + r * 0.10], fill=white)
        canvas = _alpha_layer(canvas, _strokes)

    elif kind == "quran":
        for rot in (0, 45):
            pts = [(cx + math.cos(math.radians(rot + k * 90)) * r * 0.62, cy + math.sin(math.radians(rot + k * 90)) * r * 0.62) for k in range(4)]
            canvas = _alpha_layer(canvas, lambda d, p=pts: d.polygon(p, fill=(255, 255, 255, 34)))
            canvas = _alpha_layer(canvas, lambda d, p=pts, rt=rot: d.line(p + [p[0]], fill=gold if rt == 45 else white, width=7))
        canvas = _alpha_layer(canvas, lambda d: d.ellipse([cx - r * 0.22, cy - r * 0.22, cx + r * 0.22, cy + r * 0.22], fill=(255, 255, 255, 58), outline=gold, width=6))

    elif kind == "iman":
        # Crescent moon + luminous beacon star
        canvas = _alpha_layer(canvas, lambda d: d.ellipse([cx - r * 0.48, cy - r * 0.48, cx + r * 0.48, cy + r * 0.48], fill=soft))
        def _crescent(d):
            d.ellipse([cx - r * 0.36, cy - r * 0.36, cx + r * 0.36, cy + r * 0.36], fill=white)
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer, "RGBA").ellipse([cx - r * 0.36, cy - r * 0.36, cx + r * 0.36, cy + r * 0.36], fill=white)
        # Cut out inner circle cleanly to form crescent
        mask_layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(mask_layer, "RGBA").ellipse([cx - r * 0.20, cy - r * 0.44, cx + r * 0.50, cy + r * 0.26], fill=(0, 0, 0, 255))
        crescent_alpha = Image.new("L", canvas.size, 0)
        cd = ImageDraw.Draw(crescent_alpha)
        cd.ellipse([cx - r * 0.36, cy - r * 0.36, cx + r * 0.36, cy + r * 0.36], fill=255)
        cd.ellipse([cx - r * 0.16, cy - r * 0.44, cx + r * 0.48, cy + r * 0.22], fill=0)
        c_colored = Image.new("RGBA", canvas.size, white)
        canvas.paste(c_colored, (0, 0), crescent_alpha)
        canvas = _alpha_layer(canvas, lambda d: _draw_sparkle(d, cx + r * 0.24, cy - r * 0.14, r * 0.20, fill=gold))

    elif kind == "hadith":
        # Ornate Hadith scroll with twin gold rollers & seal
        canvas = _alpha_layer(canvas, lambda d: _draw_rounded_rect(d, [cx - r * 0.44, cy - r * 0.52, cx + r * 0.44, cy + r * 0.52], 24, fill=soft, outline=white, width=7))
        def _scroll_details(d):
            _draw_rounded_rect(d, [cx - r * 0.56, cy - r * 0.54, cx + r * 0.56, cy - r * 0.40], 14, fill=gold)
            _draw_rounded_rect(d, [cx - r * 0.56, cy + r * 0.40, cx + r * 0.56, cy + r * 0.54], 14, fill=gold)
            for off in (-0.18, 0.0, 0.18):
                d.line([(cx - r * 0.28, cy + r * off), (cx + r * 0.28, cy + r * off)], fill=white, width=8)
            _draw_sparkle(d, cx, cy - r * 0.02, r * 0.12, fill=gold)
        canvas = _alpha_layer(canvas, _scroll_details)

    elif kind == "fikh":
        # Classical Fikh Justice Scales
        def _scales(d):
            d.line([(cx, cy - r * 0.48), (cx, cy + r * 0.44)], fill=white, width=9)
            _draw_rounded_rect(d, [cx - r * 0.28, cy + r * 0.40, cx + r * 0.28, cy + r * 0.52], 10, fill=gold)
            d.line([(cx - r * 0.48, cy - r * 0.30), (cx + r * 0.48, cy - r * 0.30)], fill=gold, width=9)
            d.ellipse([cx - r * 0.10, cy - r * 0.56, cx + r * 0.10, cy - r * 0.36], fill=gold)
            for side in (-1, 1):
                px = cx + side * r * 0.44
                d.line([(px, cy - r * 0.28), (px - r * 0.18, cy + r * 0.10)], fill=white, width=5)
                d.line([(px, cy - r * 0.28), (px + r * 0.18, cy + r * 0.10)], fill=white, width=5)
                d.chord([px - r * 0.22, cy - r * 0.02, px + r * 0.22, cy + r * 0.26], start=0, end=180, fill=gold, outline=white, width=4)
        canvas = _alpha_layer(canvas, _scales)

    elif kind == "sirah":
        # Historical archway dome + compass star
        dome_pts = [(cx - r * 0.46, cy + r * 0.36), (cx - r * 0.46, cy - r * 0.02), (cx + r * 0.46, cy - r * 0.02), (cx + r * 0.46, cy + r * 0.36)]
        canvas = _alpha_layer(canvas, lambda d: d.chord([cx - r * 0.46, cy - r * 0.46, cx + r * 0.46, cy + r * 0.36], start=180, end=360, fill=soft, outline=white, width=7))
        def _sirah_lines(d):
            d.line(dome_pts, fill=white, width=7)
            _draw_rounded_rect(d, [cx - r * 0.56, cy + r * 0.34, cx + r * 0.56, cy + r * 0.48], 10, fill=gold)
            d.line([(cx, cy - r * 0.62), (cx, cy - r * 0.44)], fill=gold, width=7)
            _draw_sparkle(d, cx, cy + r * 0.06, r * 0.16, fill=gold)
        canvas = _alpha_layer(canvas, _sirah_lines)

    elif kind == "grammar":
        # Classical twin columns & Arabic arch
        canvas = _alpha_layer(canvas, lambda d: _draw_rounded_rect(d, [cx - r * 0.48, cy - r * 0.38, cx + r * 0.48, cy + r * 0.42], 26, fill=soft, outline=white, width=7))
        def _pillars(d):
            _draw_rounded_rect(d, [cx - r * 0.36, cy - r * 0.18, cx - r * 0.16, cy + r * 0.36], 10, fill=white)
            _draw_rounded_rect(d, [cx + r * 0.16, cy - r * 0.18, cx + r * 0.36, cy + r * 0.36], 10, fill=white)
            d.arc([cx - r * 0.28, cy - r * 0.30, cx + r * 0.28, cy + r * 0.08], start=180, end=360, fill=gold, width=9)
            _draw_sparkle(d, cx, cy - r * 0.46, r * 0.13, fill=gold)
        canvas = _alpha_layer(canvas, _pillars)

    else:
        # Arabic Literature / Reading: Stylized open book & calligraphy pen (+ magnifier accent for reading)
        lp = [(cx - 4, cy - r * 0.28), (cx - r * 0.56, cy - r * 0.40), (cx - r * 0.56, cy + r * 0.36), (cx - 4, cy + r * 0.48)]
        rp = [(cx + 4, cy - r * 0.28), (cx + r * 0.56, cy - r * 0.40), (cx + r * 0.56, cy + r * 0.36), (cx + 4, cy + r * 0.48)]
        canvas = _alpha_layer(canvas, lambda d: d.polygon(lp, fill=soft))
        canvas = _alpha_layer(canvas, lambda d: d.polygon(rp, fill=(255, 255, 255, 86)))
        def _book_strokes(d):
            d.line(lp + [lp[0]], fill=white, width=6)
            d.line(rp + [rp[0]], fill=white, width=6)
            if kind == "reading":
                d.ellipse([cx - r * 0.24, cy - r * 0.48, cx + r * 0.28, cy + r * 0.04], outline=gold, width=9)
                d.line([(cx + r * 0.20, cy - r * 0.02), (cx + r * 0.44, cy + r * 0.24)], fill=gold, width=10)
            else:
                d.line([(cx + r * 0.16, cy + r * 0.20), (cx + r * 0.48, cy - r * 0.52)], fill=gold, width=10)
                d.ellipse([cx + r * 0.42, cy - r * 0.60, cx + r * 0.56, cy - r * 0.46], fill=gold)
        canvas = _alpha_layer(canvas, _book_strokes)

    return canvas


def _make_luxury_book_cover(out_path, title_ar, grade_ar, top_rgb, bot_rgb, kind):
    """Generates a 3D dimensional luxury textbook cover at high resolution."""
    cw, ch = 720, 960
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))

    canvas = _add_soft_shadow(canvas, [54, 48, cw - 36, ch - 18], 56, 26, alpha=110, color=(8, 28, 22))
    canvas = _alpha_layer(canvas, lambda d: _draw_rounded_rect(d, [46, 36, cw - 52, ch - 36], 52, fill=(241, 245, 249, 255), outline=(203, 213, 225, 255), width=4))

    bx1, by1, bx2, by2 = 66, 24, cw - 42, ch - 58
    bw, bh = bx2 - bx1, by2 - by1
    cover_grad = _diagonal_gradient((bw, bh), top_rgb, bot_rgb)
    sheen = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    ImageDraw.Draw(sheen, "RGBA").ellipse([bw * 0.25, -bh * 0.25, bw * 1.25, bh * 0.55], fill=(255, 255, 255, 48))
    cover_grad = Image.alpha_composite(cover_grad, sheen.filter(ImageFilter.GaussianBlur(36)))

    cover_mask = _rounded_mask((bw, bh), 48)
    canvas.paste(cover_grad, (bx1, by1), cover_mask)

    def _frames(d):
        d.line([(bx2 - 42, by1 + 12), (bx2 - 42, by2 - 12)], fill=(0, 0, 0, 72), width=8)
        d.line([(bx2 - 34, by1 + 12), (bx2 - 34, by2 - 12)], fill=(255, 255, 255, 92), width=4)
        _draw_rounded_rect(d, [bx1, by1, bx2, by2], 48, fill=None, outline=(255, 255, 255, 185), width=5)
        _draw_rounded_rect(d, [bx1 + 22, by1 + 22, bx2 - 58, by2 - 22], 34, fill=None, outline=(255, 255, 255, 76), width=3)

    canvas = _alpha_layer(canvas, _frames)

    content_cx = (bx1 + (bx2 - 48)) // 2
    canvas = _draw_cover_emblem(canvas, content_cx, by1 + int(bh * 0.42), 148, kind)

    f_title = _load_arabic_font(62 if len(title_ar) <= 11 else 52, bold=True)
    f_grade = _load_arabic_font(32, bold=True)

    def _badges_and_text(d):
        _draw_rounded_rect(d, [content_cx - 134, by1 + 52, content_cx + 134, by1 + 108], 28, fill=(0, 0, 0, 76), outline=(255, 255, 255, 96), width=2)
        _draw_ar_text(d, (content_cx, by1 + 78), "منهج ذاكر", f_grade, (253, 224, 71, 255))

        _draw_ar_text(d, (content_cx, by1 + int(bh * 0.72) + 3), title_ar, f_title, (0, 0, 0, 85))
        _draw_ar_text(d, (content_cx, by1 + int(bh * 0.72)), title_ar, f_title, (255, 255, 255, 255))

        _draw_rounded_rect(d, [content_cx - 186, by1 + int(bh * 0.81), content_cx + 186, by1 + int(bh * 0.89)], 34, fill=(0, 0, 0, 82), outline=(255, 255, 255, 98), width=2)
        _draw_ar_text(d, (content_cx, by1 + int(bh * 0.85)), grade_ar, f_grade, (255, 255, 255, 255))

    canvas = _alpha_layer(canvas, _badges_and_text)
    _antialias_save(canvas, out_path, (300, 400))


def _make_badge_icon(out_path, bg_rgba, kind):
    s = 512
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    img = _alpha_layer(img, lambda d: _draw_rounded_rect(d, [24, 24, s - 24, s - 24], 112, fill=bg_rgba))

    if kind == "prep":
        def _prep(d):
            _draw_rounded_rect(d, [168, 112, 344, 216], 48, fill=(0, 0, 0, 0), outline=(225, 29, 72, 255), width=24)
            _draw_rounded_rect(d, [136, 160, 376, 392], 60, fill=(244, 63, 94, 255))
            _draw_rounded_rect(d, [172, 252, 340, 364], 32, fill=(251, 113, 133, 255))
            _draw_rounded_rect(d, [192, 212, 320, 236], 12, fill=(254, 205, 211, 255))
        img = _alpha_layer(img, _prep)
    elif kind == "sec":
        def _sec(d):
            d.polygon([(256, 132), (408, 208), (256, 284), (104, 208)], fill=(5, 150, 105, 255))
            d.polygon([(164, 256), (256, 300), (348, 256), (348, 344), (256, 376), (164, 344)], fill=(4, 120, 87, 255))
            d.line([(388, 216), (388, 328)], fill=(245, 158, 11, 255), width=18)
            d.ellipse([368, 320, 408, 360], fill=(245, 158, 11, 255))
        img = _alpha_layer(img, _sec)
    else:
        img = _draw_cover_emblem(img, 256, 256, 148, kind)

    _antialias_save(img, out_path, (192, 192))


def _make_award_medal(out_path, top_rgb, bot_rgb, kind):
    """Generates glossy achievement medal artwork for ProgressActivity."""
    s = 480
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    img = _add_soft_shadow(img, [64, 72, s - 64, s - 56], 180, 20, alpha=85)
    medal = _diagonal_gradient((s - 120, s - 120), top_rgb, bot_rgb)
    mask = Image.new("L", (s - 120, s - 120), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, s - 121, s - 121], fill=255)
    img.paste(medal, (60, 60), mask)
    img = _alpha_layer(img, lambda d: (
        d.ellipse([60, 60, s - 60, s - 60], outline=(255, 255, 255, 195), width=8),
        d.ellipse([82, 82, s - 82, s - 82], outline=(255, 255, 255, 92), width=4),
    ))
    img = _draw_cover_emblem(img, s // 2, s // 2, 112, kind)
    img = _alpha_layer(img, lambda d: _draw_sparkle(d, s * 0.78, s * 0.22, 18))
    _antialias_save(img, out_path, (192, 192))


def generate_v2_artwork(res_dir, assets_root=None):
    """Generates all V2/V3 icons, 3D textbook covers, and hero illustrations into res/."""
    generate_v2_icons(res_dir)
    nodpi = f"{res_dir}/drawable-nodpi"
    _make_splash_logo_card(f"{nodpi}/logo_splash_card.png")
    _make_splash_rays(f"{nodpi}/splash_rays.png")
    _make_mini_book_preview(f"{nodpi}/mini_book_preview.png")
    _make_avatar_student(f"{nodpi}/avatar_student.png")
    _make_hero_study_illustration(f"{nodpi}/illus_hero_study.png")
    _make_empty_bookmarks_illus(f"{nodpi}/illus_empty_bookmarks.png")

    _make_award_medal(f"{nodpi}/badge_lab.png", (16, 185, 129), (4, 120, 87), "chem")
    _make_award_medal(f"{nodpi}/badge_hunter.png", (56, 189, 248), (3, 105, 161), "physics")
    _make_award_medal(f"{nodpi}/badge_streak.png", (251, 191, 36), (180, 83, 9), "quran")

    _make_badge_icon(f"{nodpi}/ic_stage_prep.png", (255, 228, 230, 255), "prep")
    _make_badge_icon(f"{nodpi}/ic_stage_sec.png", (209, 250, 229, 255), "sec")
    _make_badge_icon(f"{nodpi}/ic_subj_science.png", (4, 120, 87, 255), "science")
    _make_badge_icon(f"{nodpi}/ic_subj_math.png", (2, 132, 199, 255), "math")
    _make_badge_icon(f"{nodpi}/ic_subj_math12.png", (37, 99, 235, 255), "math12")
    _make_badge_icon(f"{nodpi}/ic_subj_physics.png", (3, 105, 161, 255), "physics")
    _make_badge_icon(f"{nodpi}/ic_subj_chem.png", (5, 150, 105, 255), "chem")
    _make_badge_icon(f"{nodpi}/ic_subj_bio.png", (16, 185, 129, 255), "bio")
    _make_badge_icon(f"{nodpi}/ic_subj_literature.png", (180, 83, 9, 255), "literature")
    _make_badge_icon(f"{nodpi}/ic_subj_reading.png", (14, 116, 144, 255), "reading")
    _make_badge_icon(f"{nodpi}/ic_subj_grammar.png", (109, 40, 217, 255), "grammar")
    _make_badge_icon(f"{nodpi}/ic_subj_quran.png", (6, 78, 59, 255), "quran")
    _make_badge_icon(f"{nodpi}/ic_subj_iman.png", (5, 150, 105, 255), "iman")
    _make_badge_icon(f"{nodpi}/ic_subj_hadith.png", (29, 78, 216, 255), "hadith")
    _make_badge_icon(f"{nodpi}/ic_subj_fikh.png", (109, 40, 217, 255), "fikh")
    _make_badge_icon(f"{nodpi}/ic_subj_sirah.png", (15, 118, 110, 255), "sirah")

    covers = [
        ("ic_cover_science.png", "العلوم", "الصف التاسع", (16, 185, 129), (6, 78, 59), "science"),
        ("ic_cover_math.png", "الرياضيات", "الصف التاسع", (14, 165, 233), (7, 89, 133), "math"),
        ("ic_cover_math12.png", "الرياضيات", "الثالث الثانوي", (59, 130, 246), (30, 58, 138), "math12"),
        ("ic_cover_physics.png", "الفيزياء", "الثالث الثانوي", (14, 165, 233), (12, 74, 110), "physics"),
        ("ic_cover_chem.png", "الكيمياء", "الثالث الثانوي", (16, 185, 129), (6, 78, 59), "chem"),
        ("ic_cover_bio.png", "الأحياء", "الثالث الثانوي", (52, 211, 153), (6, 95, 70), "bio"),
        ("ic_cover_literature.png", "الأدب والنصوص", "الثالث الثانوي", (217, 119, 6), (120, 53, 15), "literature"),
        ("ic_cover_reading.png", "القراءة", "الثالث الثانوي", (56, 189, 248), (7, 89, 133), "reading"),
        ("ic_cover_grammar.png", "النحو والصرف", "الثالث الثانوي", (139, 92, 246), (76, 29, 149), "grammar"),
        ("ic_cover_quran.png", "القرآن الكريم", "الثالث الثانوي", (5, 150, 105), (2, 44, 34), "quran"),
        ("ic_cover_iman.png", "الإيمان", "الثالث الثانوي", (16, 185, 129), (6, 78, 59), "iman"),
        ("ic_cover_hadith.png", "الحديث", "الثالث الثانوي", (37, 99, 235), (30, 58, 138), "hadith"),
        ("ic_cover_fikh.png", "الفقه", "الثالث الثانوي", (124, 58, 237), (59, 7, 100), "fikh"),
        ("ic_cover_sirah.png", "السيرة النبوية", "الثالث الثانوي", (13, 148, 136), (19, 78, 74), "sirah"),
    ]
    for fname, title_ar, grade_ar, top_rgb, bot_rgb, kind in covers:
        _make_luxury_book_cover(f"{nodpi}/{fname}", title_ar, grade_ar, top_rgb, bot_rgb, kind)
