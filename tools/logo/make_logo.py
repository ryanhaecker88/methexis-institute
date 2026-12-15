#!/usr/bin/env python3
"""Makes the Institute's logo files from its painted emblem, source.png.

The white plaque is painted out in the blue of the plate, using the paper
texture of the emblem itself; the name is set across the middle in one line of
letterspaced Cormorant Garamond capitals; and the grey background is made
transparent. Writes the large logo, the header logo and the browser tab icons.

Run from anywhere:  python3 tools/logo/make_logo.py
Needs Pillow, numpy, OpenCV (cv2), fontTools and brotli.
"""
import io
import os

import cv2
import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.normpath(os.path.join(HERE, '..', '..', 'docs'))
IMG = os.path.join(DOCS, 'img')
SRC = os.path.join(HERE, 'source.png')
FONT = os.path.join(DOCS, 'fonts', 'cormorant-garamond-latin-600-normal.woff2')

BG = np.array([247, 247, 247], float)   # the grey behind the emblem in source.png
PLAQUE = (232, 491, 999, 844)          # x0, y0, x1, y1 of the white plaque, painted out
TEXTURES = [(425, 870, 640, 1080),     # plain stretches of blue whose paper texture is borrowed:
            (925, 185, 1045, 305),     # the light facet, the disc at the top right
            (1025, 1020, 1145, 1140)]  # and the disc at the bottom right
PLATE_BLUE = np.array([108, 136, 186], float)
NAME = 'METHEXIS INSTITUTE'
NAVY = np.array([22, 59, 103], float)  # the navy of the lettering in the October logo
CENTRE = (616, 668)                    # centre of the plate across, centre of the plaque down
SPAN = 1150                            # width of the line of lettering
CAP = 58                               # cap height of the lettering


def background_alpha(img):
    """1 inside the emblem, 0 on the grey around it, soft along the edge."""
    dist = np.abs(img - BG).max(axis=2)
    near = (dist <= 10).astype(np.uint8)
    n, labels = cv2.connectedComponents(near, connectivity=4)
    edge = np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]]))
    bg = np.isin(labels, edge[edge != 0]) & (near == 1)
    alpha = np.where(bg, 0.0, 1.0)
    band = cv2.dilate(bg.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & ~bg
    alpha[band] = np.clip((dist[band] - 4) / 24, 0, 1)
    # keep the emblem's shapes (the red disc at the top right stands apart from the rest),
    # dropping stray specks such as the screenshot's rounded corners
    n, labels, stats, _ = cv2.connectedComponentsWithStats((alpha > 0.5).astype(np.uint8), connectivity=8)
    big = [i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] > 5000]
    keep = cv2.dilate(np.isin(labels, big).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    return np.where(keep, alpha, 0.0)


def paper_texture(img, w, h, tile=96, step=60, seed=7):
    """Paper texture for a w x h area, pieced together from plain blue parts of the emblem:
    random squares, turned and flipped, blended into one another so nothing visibly repeats."""
    sources = []
    for x0, y0, x1, y1 in TEXTURES:
        p = img[y0:y1, x0:x1]
        d = (p - cv2.GaussianBlur(p, (0, 0), 10)).mean(axis=2)
        sources.append(d / d.std())
    rng = np.random.default_rng(seed)
    window = np.outer(np.sin(np.linspace(0, np.pi, tile)), np.sin(np.linspace(0, np.pi, tile)))
    acc = np.zeros((h + 2 * tile, w + 2 * tile))
    weight = np.full_like(acc, 1e-9)
    for y in range(0, h + tile, step):
        for x in range(0, w + tile, step):
            s = sources[rng.integers(len(sources))]
            sy, sx = rng.integers(0, s.shape[0] - tile + 1), rng.integers(0, s.shape[1] - tile + 1)
            p = np.rot90(s[sy:sy + tile, sx:sx + tile], rng.integers(4))
            if rng.integers(2):
                p = p[:, ::-1]
            acc[y:y + tile, x:x + tile] += window * p
            weight[y:y + tile, x:x + tile] += window ** 2
    tex = (acc / np.sqrt(weight))[tile:tile + h, tile:tile + w]
    return tex / tex.std()


def paint_out_plaque(img):
    x0, y0, x1, y1 = PLAQUE
    w, h = x1 - x0, y1 - y0
    tex = 14 * paper_texture(img, w, h)
    yy, xx = np.mgrid[0:h, 0:w]
    light = 8 * (0.5 - yy / h) + 4 * (0.5 - xx / w)   # a little lighter towards the top left
    fill = PLATE_BLUE[None, None, :] + (light + tex)[..., None]
    shade = 1 - 0.16 * np.exp(-yy / 9)                # the dome's shadow along the top
    img[y0:y1, x0:x1] = np.clip(fill * shade[..., None], 0, 255)


def lettering(size_wh):
    """The name as a mask, letterspaced to SPAN and centred on CENTRE."""
    tt = TTFont(FONT)
    tt.flavor = None
    buf = io.BytesIO()
    tt.save(buf)
    font = ImageFont.truetype(io.BytesIO(buf.getvalue()), 100)
    l, t, r, b = font.getbbox('H')
    font = ImageFont.truetype(io.BytesIO(buf.getvalue()), round(100 * CAP / (b - t)))
    advances = [font.getlength(ch) for ch in NAME]
    first, last = font.getbbox(NAME[0]), font.getbbox(NAME[-1])
    natural = sum(advances[:-1]) - first[0] + last[2]
    track = (SPAN - natural) / (len(NAME) - 1)
    l, t, r, b = font.getbbox('H')
    mask = Image.new('L', size_wh, 0)
    draw = ImageDraw.Draw(mask)
    x = CENTRE[0] - SPAN / 2 - first[0]
    y = CENTRE[1] - (t + b) / 2
    for ch, adv in zip(NAME, advances):
        draw.text((x, y), ch, font=font, fill=255)
        x += adv + track
    return np.asarray(mask, float) / 255


def main():
    img = np.asarray(Image.open(SRC).convert('RGB')).astype(float)
    alpha = background_alpha(img)
    paint_out_plaque(img)
    h, w, _ = img.shape
    text = lettering((w, h))
    # raised slightly from the paper: a soft shadow below right and a faint light edge above left
    shadow = cv2.GaussianBlur(np.roll(np.roll(text, 2, axis=0), 2, axis=1), (0, 0), 1.6)
    img *= (1 - 0.28 * shadow)[..., None]
    lit = cv2.GaussianBlur(np.clip(np.roll(np.roll(text, -2, axis=0), -2, axis=1) - text, 0, 1), (0, 0), 0.8)
    img += (255 - img) * (0.32 * lit)[..., None]
    # the letters take the paper texture too, faintly
    grain = (img.mean(axis=2) - cv2.GaussianBlur(img.mean(axis=2), (0, 0), 6)) * 0.25
    ink = NAVY[None, None, :] + grain[..., None]
    img = img * (1 - text[..., None]) + ink * text[..., None]
    alpha = np.maximum(alpha, np.maximum(text, shadow * 0.28))
    # take the grey back out of the soft edge, so no light fringe shows on dark backgrounds
    a = alpha[..., None]
    edge = (a > 0.04) & (a < 1)
    img = np.where(edge, (img - (1 - a) * BG) / np.maximum(a, 0.04), img)
    rgba = np.dstack([np.clip(img, 0, 255), np.clip(alpha * 255, 0, 255)]).round().astype(np.uint8)
    logo = Image.fromarray(rgba, 'RGBA')
    logo = logo.crop(logo.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox())
    pad = 12
    framed = Image.new('RGBA', (logo.width + 2 * pad, logo.height + 2 * pad), (0, 0, 0, 0))
    framed.paste(logo, (pad, pad))
    logo = framed
    logo.save(os.path.join(IMG, 'methexis-institute-logo.png'), optimize=True)

    def scaled(height, sharpen=0):
        width = round(logo.width * height / logo.height)
        small = logo.convert('RGBa').resize((width, height), Image.LANCZOS, reducing_gap=3.0).convert('RGBA')
        if sharpen:
            rgb = small.convert('RGB').filter(ImageFilter.UnsharpMask(radius=0.6, percent=sharpen, threshold=0))
            small = Image.merge('RGBA', (*rgb.split(), small.getchannel('A')))
        return small

    def square(side, height, background=None, sharpen=0):
        mark = scaled(height, sharpen)
        canvas = Image.new('RGBA', (side, side), background or (0, 0, 0, 0))
        canvas.alpha_composite(mark, ((side - mark.width) // 2, (side - mark.height) // 2))
        return canvas if background is None else canvas.convert('RGB')

    for suffix, height in (('', 48), ('@2x', 96), ('@3x', 144)):
        scaled(height, 40 if height < 100 else 0).save(os.path.join(IMG, f'logo-mark{suffix}.png'), optimize=True)
    square(32, 32, sharpen=60).save(os.path.join(IMG, 'favicon-32.png'), optimize=True)
    square(192, 192).save(os.path.join(IMG, 'favicon-192.png'), optimize=True)
    square(180, 150, background=(255, 255, 255, 255)).save(os.path.join(IMG, 'apple-touch-icon.png'), optimize=True)
    print('logo', logo.size, '; header logo', scaled(48).size)


if __name__ == '__main__':
    main()
