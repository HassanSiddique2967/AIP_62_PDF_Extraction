# PDF Extraction Libraries Comparison

## How to Run

1. Clone/download the project folder.  
2. Install dependencies in your virtual environment:

# PDF Extraction Libraries Comparison

This project compares three popular Python libraries for PDF extraction: **PyMuPDF (fitz)**, **PDFMiner.six**, and **pdfplumber**. It evaluates their performance on text, table, and image extraction, as well as speed and output quality.

---

## Project Structure

```
├── compare_main.py              # Main script to run all extractors and compare results
├── extract_pdfminer.py          # PDFMiner extraction logic
├── extract_pdfplumber.py        # pdfplumber extraction logic
├── extract_pymupdf.py           # PyMuPDF extraction logic
├── Technical_Report.pdf         # Example/test PDF
├── output/                      # All extraction outputs
│   ├── summary.json             # Overall comparison summary
│   ├── pdfminer/                # PDFMiner outputs
│   ├── pdfplumber/              # pdfplumber outputs
│   └── pymupdf/                 # PyMuPDF outputs
└── README.md
```

---

## Quick Start

1. **Clone or download** this repository.
2. **Set up a virtual environment** (recommended):
   ```powershell
   python -m venv pdf_extraction
   .\pdf_extraction\Scripts\activate
   ```
3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```
4. **Add your PDF file** (e.g., `Technical_Report.pdf`) to the project folder.
5. **Run the main comparison script:**
   ```powershell
   python compare_main.py
   ```
6. **View results** in the `output/` directory:
   - Extracted text files
   - Table CSVs (from pdfplumber)
   - Image files and metadata
   - `summary.json` for overall comparison

---

## Libraries Compared

- **PyMuPDF (fitz):** Fast, reliable text and image extraction.
- **PDFMiner.six:** Detailed layout and text extraction, best for layout-sensitive parsing.
- **pdfplumber:** Best for table extraction and structured documents.

---

## Implementation Details

- `extract_pymupdf.py`: Extracts text and images using PyMuPDF.
- `extract_pdfminer.py`: Extracts text and layout information using PDFMiner.six.
- `extract_pdfplumber.py`: Extracts text, tables, and images using pdfplumber.
- Each script writes results to its own subfolder in `output/`.

### Error Handling

*Note:* If you encounter `TypeError: Object of type PDFStream is not JSON serializable` with pdfplumber, it is due to non-JSON-serializable image metadata. The code filters metadata to keep only JSON-safe fields.

---

## Example Results

```
{
  "pymupdf": {
    "time": 0.60,
    "chars": 8996,
    "pages": 5,
    "images": 2
  },
  "pdfminer": {
    "time": 0.85,
    "chars": 9029,
    "pages": 5,
    "layout_items": 83
  },
  "pdfplumber": {
    "time": 0.98,
    "chars": 8808,
    "pages": 5,
    "tables": 2,
    "images_meta": 2
  }
}
```

---

##  Analysis

| Library        | Speed (s) | Text Chars | Pages | Images | Tables | Best For                      |
|--------------- |-----------|------------|-------|--------|--------|-------------------------------|
| PyMuPDF        | 0.60      | 8996       | 5     | 2      | 0      | Speed, text & image extraction|
| PDFMiner.six   | 0.85      | 9029       | 5     | 0      | 0      | Layout-sensitive parsing      |
| pdfplumber     | 0.98      | 8808       | 5     | 2      | 2      | Table extraction              |

---

## 🏁 Conclusion

- **PyMuPDF**: Use for fast, general-purpose extraction (text/images).
- **PDFMiner.six**: Use for precise text positioning and layout analysis.
- **pdfplumber**: Use if table extraction is essential.

Each library has its strengths; choose based on your document and extraction needs.
pdfplumber


