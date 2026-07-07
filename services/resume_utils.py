import re


def extract_name(text: str) -> str:
    """Heuristic to extract a display name from a resume text.

    Tries several common patterns (NAME:, first title-cased line, email-line
    clues) and falls back to the first two words of the first non-empty line.
    """
    if not text:
        return "<unknown>"
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    # look for explicit 'name' label
    for ln in lines[:10]:
        m = re.search(r"name\s*[:\-]\s*(.+)", ln, flags=re.I)
        if m:
            name = m.group(1).strip()
            # remove trailing contact info
            name = re.split(r"\||,|\\(|\\)", name)[0].strip()
            return name
    # look for lines with two or three Title-cased words
    for ln in lines[:6]:
        words = re.findall(r"[A-Za-z]+", ln)
        if 1 < len(words) <= 4 and all(w[0].isupper() for w in words if w):
            return " ".join(words[:3])
    # find line containing email and take words before it
    for ln in lines[:8]:
        if re.search(r"\S+@\S+", ln):
            parts = re.split(r"\s+", ln)
            # words before the email
            for i, p in enumerate(parts):
                if re.search(r"\S+@\S+", p):
                    return " ".join(parts[:i]) or parts[i]
    # fallback: first two words of first non-empty line
    first = lines[0] if lines else "<unknown>"
    words = re.findall(r"[A-Za-z]+", first)
    if not words:
        return "<unknown>"
    return " ".join(words[:2])


def get_display_names(documents):
    return [extract_name(d) for d in documents]
