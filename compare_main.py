import os, time, json
from extract_pymupdf import extract_with_pymupdf
from extract_pdfminer import extract_with_pdfminer
from extract_pdfplumber import extract_with_pdfplumber

def ensure_dir(d):
    os.makedirs(d, exist_ok=True)
    return d

def time_it(fn, *args, **kwargs):
    t0 = time.perf_counter()
    res = fn(*args, **kwargs)
    elapsed = time.perf_counter() - t0
    return res, elapsed

def main():

    pdf_path = "Technical_Report.pdf"
    out_dir = ensure_dir("output")

    results = {}

    # PyMuPDF
    pm_dir = ensure_dir(os.path.join(out_dir, "pymupdf"))
    res, t = time_it(extract_with_pymupdf, pdf_path, pm_dir)
    results["pymupdf"] = {
        "time": t,
        "chars": len(res["text_full"]),
        "pages": res["page_count"],
        "images": len(res["images_meta"])
    }

    # PDFMiner
    pmn_dir = ensure_dir(os.path.join(out_dir, "pdfminer"))
    res, t = time_it(extract_with_pdfminer, pdf_path, pmn_dir)
    results["pdfminer"] = {
        "time": t,
        "chars": len(res["text_full"]),
        "pages": res["page_count"],
        "layout_items": len(res["layout_items"])
    }

    # pdfplumber
    pl_dir = ensure_dir(os.path.join(out_dir, "pdfplumber"))
    res, t = time_it(extract_with_pdfplumber, pdf_path, pl_dir)
    results["pdfplumber"] = {
        "time": t,
        "chars": len(res["text_full"]),
        "pages": res["page_count"],
        "tables": len(res["tables"]),
        "images_meta": len(res["images_meta"])
    }

    # Save summary
    with open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("\n=== Summary ===")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
