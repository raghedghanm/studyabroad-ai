"""Split long text into overlapping chunks, preferring sentence/paragraph boundaries."""
import re


def clean_text(text: str) -> str:
    """Normalise whitespace and remove PDF hyphenation at line ends."""
    text = text.replace("\u00a0", " ")
    text = re.sub(r"-\n(\w)", r"\1", text)      # "inscrip-\ntion" -> "inscription"
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 150) -> list[str]:
    """Return chunks of about `chunk_size` characters.

    Each chunk ends at the last paragraph or sentence break found in its second half,
    and the next chunk starts `overlap` characters earlier so no idea is cut in two.
    """
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")
    text = clean_text(text)
    if not text:
        return []

    chunks, start = [], 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        if end < len(text):
            window = text[start:end]
            # best break point: paragraph, then sentence end, then space
            for sep in ("\n\n", ". ", "? ", "! ", "\n", " "):
                cut = window.rfind(sep)
                if cut > chunk_size // 2:
                    end = start + cut + len(sep)
                    break
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks
