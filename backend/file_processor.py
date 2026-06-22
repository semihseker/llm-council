"""Extract text content from uploaded files."""

import io
from pypdf import PdfReader


def extract_text_from_file(filename: str, content: bytes) -> str:
    ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
    if ext == 'pdf':
        reader = PdfReader(io.BytesIO(content))
        return '\n'.join(
            page.extract_text() or '' for page in reader.pages
        ).strip()
    return content.decode('utf-8', errors='replace').strip()


async def build_augmented_query(content: str, files: list) -> str:
    if not files:
        return content
    parts = [content, '\n\n---\nEk Dosyalar:\n']
    for f in files:
        raw = await f.read()
        text = extract_text_from_file(f.filename, raw)
        parts.append(f'**{f.filename}:**\n{text}\n')
    return '\n'.join(parts)
