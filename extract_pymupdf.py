import os
import fitz  # PyMuPDF
import json

def ensure_dir(d):
    os.makedirs(d, exist_ok=True)
    return d

def extract_with_pymupdf(pdf_path, out_dir):
    doc = fitz.open(pdf_path)
    doc_meta = doc.metadata
    pages = doc.page_count

    txt_full = []
    blocks_all = []
    images_saved = []
    images_meta = []
    img_out_dir = ensure_dir(os.path.join(out_dir, "images"))

    for p in range(doc.page_count):
        page = doc.load_page(p)
        text = page.get_text("text") or ""
        txt_full.append(text)

        # structured dict mode
        d = page.get_text("dict")
        for b in d.get("blocks", []):
            btext = ""
            for line in b.get("lines", []):
                for span in line.get("spans", []):
                    btext += span.get("text", "")
                btext += "\n"
            blocks_all.append({
                "page": p+1,
                "bbox": b.get("bbox"),
                "type": b.get("type"),
                "text": btext.strip()
            })

        # images
        images = page.get_images(full=True)
        for i_idx, img in enumerate(images):
            xref = img[0]
            base = doc.extract_image(xref)
            img_bytes = base.get("image")
            ext = base.get("ext", "png")
            fname = os.path.join(img_out_dir, f"p{p+1}_img{i_idx+1}.{ext}")
            with open(fname, "wb") as fo:
                fo.write(img_bytes)
            images_saved.append(fname)
            images_meta.append({
                "page": p+1,
                "xref": xref,
                "ext": ext,
                "width": base.get("width"),
                "height": base.get("height"),
                "colorspace": base.get("colorspace"),
                "fname": fname
            })

    out = {
        "metadata": doc_meta,
        "page_count": pages,
        "text_full": "\n\n".join(txt_full),
        "per_page_texts": txt_full,
        "blocks": blocks_all,
        "images_meta": images_meta,
        "images_saved": images_saved,
    }

    # Save outputs
    with open(os.path.join(out_dir, "pymupdf_text.txt"), "w", encoding="utf-8") as f:
        f.write(out["text_full"])
    with open(os.path.join(out_dir, "pymupdf_blocks.json"), "w", encoding="utf-8") as f:
        json.dump(blocks_all, f, indent=2, ensure_ascii=False)
    with open(os.path.join(out_dir, "pymupdf_images_meta.json"), "w", encoding="utf-8") as f:
        json.dump(images_meta, f, indent=2, ensure_ascii=False)

    return out
