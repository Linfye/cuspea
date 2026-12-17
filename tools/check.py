"""Check the typeset book and navigation. Requires PyMuPDF."""
from pathlib import Path
import re
import sys
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "output/pdf/main.pdf"
book = pymupdf.open(pdf)
assert len(book) == 378, f"Unexpected page count: {len(book)}"
assert len(book.get_toc()) == 60, "Check bookmarks"


def targets(number):
    return {link.get("page", -2) + 1 for link in book[number - 1].get_links()}


for i, page in enumerate(book, 1):
    assert page.get_text().strip(), f"Blank page {i}"
    assert all(1 <= target <= len(book) for target in targets(i)), f"Invalid link on {i}"
    if 80 <= i <= 143:
        assert not page.get_images(), f"Raster art in typeset physics on {i}"
        assert i + 235 in targets(i), f"Missing source link on {i}"
        assert i in targets(i + 235), f"Missing return link to {i}"
        assert book[i + 234].get_images(), f"Missing reference scan for {i}"
    if 21 <= i <= 24:
        entries = (ROOT / f"pages/{i}.tex").read_text(encoding="utf-8")
        expected = set(map(int, re.findall(r"\\Entry\{(\d+)\}", entries)))
        assert expected <= targets(i), f"Check contents on page {i}"

physics = [ROOT / f"physics/{n}.tex" for n in range(69, 133)]
text = "\n".join(path.read_text(encoding="utf-8") for path in physics)
figures = re.findall(r"\\Fig\{(.*?)\}", text)
assert len(figures) == len(set(figures)) == 42
assert set(figures) == {path.stem for path in (ROOT / "figures").glob("*.tex")}
roster = "".join((ROOT / f"pages/{n}.tex").read_text(encoding="utf-8")
                 for n in range(205, 271))
assert len(re.findall(r"\}\{[男女]\}", roster)) == 915
log = pdf.with_suffix(".log")
if log.is_file():
    warnings = re.findall(r"^.*(?:Overfull \\[hv]box|Missing character:).*$",
                          log.read_text(encoding="utf-8", errors="replace"), re.M)
    assert not warnings, "\n".join(warnings)
print(f"{len(book)} pages, {len(figures)} TikZ groups, 64 scan pairs, 915 roster rows. OK")
