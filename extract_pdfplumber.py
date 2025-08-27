# extract_pdfplumber.py
import os
import json
import csv
import pdfplumber

def ensure_dir(d):
    os.makedirs(d, exist_ok=True)
    return d

def _safe_json_dict(d: dict) -> dict:
    """Keep only JSON serializable values (str, int, float, bool, None)."""
    safe = {}
    for k, v in d.items():
        if isinstance(v, (str, int, float, bool)) or v is None:
            safe[k] = v
        else:
            safe[k] = str(type(v))  # store type info instead of object
    return safe

def extract_with_pdfplumber(pdf_path, out_dir):
    tables_info = []
    page_texts = []
    images_metadata = []

    with pdfplumber.open(pdf_path) as pdf:
        for p_idx, page in enumerate(pdf.pages, start=1):
            text = page.extract_text() or ""
            page_texts.append(text)

            # --- Extract tables ---
            tables = page.extract_tables()
            for t_idx, table in enumerate(tables, start=1):
                csv_fname = os.path.join(out_dir, f"pdfplumber_table_p{p_idx}_t{t_idx}.csv")
                with open(csv_fname, "w", newline="", encoding="utf-8") as cf:
                    writer = csv.writer(cf)
                    for row in table:
                        writer.writerow([cell if cell else "" for cell in row])
                tables_info.append({
                    "page": p_idx,
                    "table_index": t_idx,
                    "csv": csv_fname,
                    "rows": len(table)
                })

            # --- Extract images metadata (SAFE) ---
            for im in page.images:
                iminfo = _safe_json_dict(im)
                iminfo["page"] = p_idx
                images_metadata.append(iminfo)

    full_text = "\n\n".join(page_texts)

    # --- Save outputs ---
    with open(os.path.join(out_dir, "pdfplumber_text.txt"), "w", encoding="utf-8") as f:
        f.write(full_text)

    with open(os.path.join(out_dir, "pdfplumber_tables_index.json"), "w", encoding="utf-8") as f:
        json.dump(tables_info, f, indent=2, ensure_ascii=False)

    with open(os.path.join(out_dir, "pdfplumber_images_meta.json"), "w", encoding="utf-8") as f:
        json.dump(images_metadata, f, indent=2, ensure_ascii=False)

    return {
        "page_count": len(page_texts),
        "text_full": full_text,
        "per_page_texts": page_texts,
        "tables": tables_info,
        "images_meta": images_metadata
    }
