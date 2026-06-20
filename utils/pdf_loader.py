from pypdf import PdfReader

MAX_CHARS = 12000  # ~3000 token buffer aman untuk prompt + respons


def load_pdf(uploaded_file):
    """Extract text from an uploaded PDF file.

    Handles pages that return None from extract_text() (e.g. scanned
    images with no extractable text layer) so the app doesn't crash.
    Teks dipotong otomatis agar tidak melebihi batas token model.
    """

    pdf = PdfReader(uploaded_file)

    text = ""

    for page in pdf.pages:
        page_text = page.extract_text() or ""
        text += page_text
        if len(text) >= MAX_CHARS:
            break

    text = text[:MAX_CHARS]

    if len(text) == MAX_CHARS:
        # Potong di akhir kalimat agar tidak terpotong di tengah kata
        last_period = max(text.rfind(". "), text.rfind("\n"))
        if last_period > MAX_CHARS * 0.8:
            text = text[:last_period + 1]

    return text.strip()