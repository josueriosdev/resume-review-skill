import sys
from pathlib import Path

import pymupdf


def main(pdf_path, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(pdf_path)
    print(f"pages: {len(doc)}")
    print(f"page_size_pt: {doc[0].rect.width:.0f}x{doc[0].rect.height:.0f}")
    fonts = set()
    sizes = []
    links = []
    for i, page in enumerate(doc, 1):
        pix = page.get_pixmap(dpi=150)
        pix.save(out / f"page-{i}.png")
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    if span["text"].strip():
                        fonts.add(span["font"])
                        sizes.append(round(span["size"], 1))
        links.extend(l["uri"] for l in page.get_links() if l.get("uri"))
        (out / f"page-{i}.txt").write_text(page.get_text())
    print(f"fonts: {sorted(fonts)}")
    print(f"font_sizes: {sorted(set(sizes))}")
    print(f"links: {links}")
    print(f"images: {out}/page-N.png  text: {out}/page-N.txt")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "/tmp/resume-review")
