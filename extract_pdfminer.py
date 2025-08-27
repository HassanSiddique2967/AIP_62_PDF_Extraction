import os
import json
from pdfminer.high_level import extract_pages
from pdfminer.layout import LAParams, LTTextContainer

def ensure_dir(d):
    os.makedirs(d, exist_ok=True)
    return d

def extract_with_pdfminer(pdf_path, out_dir):
    laparams = LAParams()
    page_texts = []
    layout_items = []
    page_idx = 0

    for page_layout in extract_pages(pdf_path, laparams=laparams):
        page_idx += 1
        pg_text = ""
        for element in page_layout:
            if isinstance(element, LTTextContainer):
                bbox = element.bbox
                text = element.get_text()
                pg_text += text
                layout_items.append({
                    "page": page_idx,
                    "bbox": bbox,
                    "text": text.strip()
                })
        page_texts.append(pg_text)

    full_text = "\n\n".join(page_texts)

    with open(os.path.join(out_dir, "pdfminer_text.txt"), "w", encoding="utf-8") as f:
        f.write(full_text)
    with open(os.path.join(out_dir, "pdfminer_layout.json"), "w", encoding="utf-8") as f:
        json.dump(layout_items, f, indent=2, ensure_ascii=False)

    return {
        "page_count": len(page_texts),
        "text_full": full_text,
        "per_page_texts": page_texts,
        "layout_items": layout_items
    }
