"""Measure both text directions and scan ink in output/pdf/main.pdf.

Requires pymupdf and numpy. Positive scan skew means the right edge is lower.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pymupdf as fitz


def angle(im):
    """Find the rotation that concentrates dark pixels in horizontal rows."""
    h, w = im.shape
    y, x = np.where(im < 130)
    if len(y) < 500:
        raise ValueError("Insufficient scan ink")

    def score(t):
        z = y + (w / 2 - x) * np.tan(np.radians(t)) + w
        r = z.astype(int)
        k = z - r
        v = np.bincount(r, weights=1-k, minlength=h+2*w)
        v += np.bincount(r+1, weights=k, minlength=h+2*w)
        return np.sum(np.convolve(v, [.25, .5, .25]) ** 2)

    best = max(np.arange(-1.5, 1.51, .10), key=score)
    return round(float(max(np.arange(best-.09, best+.091, .01), key=score)), 2)


def crop(page):
    pix = page.get_pixmap(matrix=fitz.Matrix(4, 4), clip=fitz.Rect(45, 75, 369, 515),
                          colorspace=fitz.csGRAY)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)


def main():
    book = fitz.open(Path(__file__).resolve().parents[1] / "output/pdf/main.pdf")
    assert len(book) == 378
    count = rules = 0
    for i, page in enumerate(book, 1):
        assert page.rotation == 0, i
        for block in page.get_text("dict", flags=fitz.TEXTFLAGS_TEXT)["blocks"]:
            for line in block.get("lines", []):
                if abs(line["dir"][1]) > 1e-5:
                    label = "".join(s["text"] for s in line["spans"]).strip()
                    assert i == 128 and label == "current", (i, label)
                else:
                    count += 1
        for drawing in page.get_drawings():
            for item in drawing["items"]:
                if item[0] == "l":
                    p, q = item[1:3]
                    if abs(p.x-q.x) > 200 and abs(p.y-q.y) < 5:
                        assert abs(p.y-q.y) < .01, (i, p, q)
                        rules += 1
    print(f"{count} horizontal text lines, {rules} long horizontal segments")
    images = [crop(book[i]) for i in range(314, 378)]
    with ThreadPoolExecutor(4) as pool:
        residual = list(pool.map(angle, images))
    print("Skew estimates for PDF pages 315-378 in degrees:", residual)
    assert max(map(abs, residual)) <= .05


if __name__ == "__main__":
    main()
