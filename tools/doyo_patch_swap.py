#!/usr/bin/env python3
"""이미 렌더된 도요명리 카드(1080x1350)의 납작한 띠 한자 배지를 자수 패치(tools/doyo_badges)로 교체.
사용: python3 doyo_patch_swap.py IMAGE.jpg 자축인 ...  (지지 한글을 배지 위→아래 순서로)"""
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "doyo_badges")
Z = "자축인묘진사오미신유술해"; R = ["ja","chuk","in","myo","jin","sa","o","mi","sin","yu","sul","hae"]

def boxes(a):
    a = a.astype(int); lum = a.mean(2); sat = a.max(2) - a.min(2)
    m = (lum < 200) & ((sat > 25) | (lum < 150))
    m[:, :60] = False; m[:, 300:] = False; m[:200] = False
    m = ndimage.binary_closing(m, iterations=6)
    lab, _ = ndimage.label(m); out = []
    for sl in ndimage.find_objects(lab):
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        if x1 - x0 > 60 and y1 - y0 > 60: out.append((x0, y0, x1, y1))
    return sorted(out, key=lambda b: b[1])

def swap(path, zs):
    im = Image.open(path).convert("RGB"); a = np.asarray(im); g = a.astype(int).mean(2)
    bx = boxes(a)
    if len(bx) != len(zs): raise SystemExit(f"{path}: 배지 {len(bx)}개 감지, 지지 {len(zs)}개 — 중단")
    for (x0, y0, x1, y1), z in zip(bx, zs):
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        reg = g[y0 - 20:y1 + 20, x1 + 2:x1 + 140]; cols = np.where((reg < 170).any(0))[0]
        ts = x1 + 2 + (cols.min() if len(cols) else 138)
        s = int(min(y1 - y0 + 6, x1 - x0 + 16, 2 * (ts - 8 - cx)))
        bg = im.getpixel((x0 - 8, int(cy)))
        im.paste(bg, (x0 - 3, y0 - 3, x1 + 3, y1 + 3))
        p = Image.open(os.path.join(D, f"{Z.index(z):02d}_{R[Z.index(z)]}.png")).convert("RGBA").resize((s, s), Image.LANCZOS)
        im.paste(p, (int(cx - s / 2), int(cy - s / 2)), p)
    im.save(path, quality=95)

if __name__ == "__main__":
    swap(sys.argv[1], list("".join(sys.argv[2:])))
