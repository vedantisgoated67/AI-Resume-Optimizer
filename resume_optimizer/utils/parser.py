import PyPDF2

def parse_resume(file):
    filename = getattr(file, "name", "")

    if filename.lower().endswith('.pdf'):
        try:
            file.seek(0)
        except Exception:
            pass

        reader = PyPDF2.PdfReader(file)
        text_parts = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
        return "\n".join(text_parts)
    elif filename.lower().endswith('.txt'):
        raw = file.read()
        if isinstance(raw, bytes):
            return raw.decode('utf-8', errors='replace')
        return raw
    return ""