import importlib.util
for m in ['fitz','PyPDF2','pypdf','pdfplumber','camelot','tabula']:
    print(m, bool(importlib.util.find_spec(m)))
