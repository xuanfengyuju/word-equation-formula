"""Formula segment detection for mixed Chinese/English documents."""

from .constants import SUB, SUP, GRK, FUNC, CIRCLED


def _is_cjk(ch: str) -> bool:
    cp = ord(ch)
    if 0x4E00 <= cp <= 0x9FFF:
        return True
    if 0x3400 <= cp <= 0x4DBF:
        return True
    if 0x20000 <= cp <= 0x2A6DF:
        return True
    if 0xFF00 <= cp <= 0xFFEF:
        return True
    if cp in (0x3000, 0x3001, 0x3002, 0xFF01, 0xFF0C, 0xFF0E, 0xFF1A, 0xFF1B):
        return True
    return False


def find_segments(paragraph_text: str) -> list:
    if not paragraph_text:
        return []

    n = len(paragraph_text)
    is_formula = [False] * n

    for i, ch in enumerate(paragraph_text):
        if ch in SUB or ch in SUP or ch in GRK or ch in CIRCLED:
            is_formula[i] = True
            continue
        if ch == "_" and i > 0 and paragraph_text[i - 1].isalpha():
            is_formula[i] = True
            is_formula[i - 1] = True
            continue
        if ch == "[" and i > 0 and paragraph_text[i - 1].isalpha():
            is_formula[i] = True
            is_formula[i - 1] = True
            continue
        if ch == "(" and i > 0 and paragraph_text[i - 1].isalpha():
            ws = i
            while ws > 0 and paragraph_text[ws - 1].isalpha():
                ws -= 1
            word = paragraph_text[ws:i]
            if word not in FUNC:
                is_formula[i] = True
                for j in range(ws, i):
                    is_formula[j] = True
            continue

    for i, ch in enumerate(paragraph_text):
        if ch in "=+-":
            if i > 0 and is_formula[i - 1]:
                is_formula[i] = True
                continue
            if i < n - 1 and is_formula[i + 1]:
                is_formula[i] = True

    for i, ch in enumerate(paragraph_text):
        if _is_cjk(ch):
            is_formula[i] = False

    for _ in range(3):
        for i in range(1, n):
            if is_formula[i] and not is_formula[i - 1]:
                ch = paragraph_text[i - 1]
                if not _is_cjk(ch) and ch != " ":
                    is_formula[i - 1] = True
        for i in range(n - 2, -1, -1):
            if is_formula[i] and not is_formula[i + 1]:
                ch = paragraph_text[i + 1]
                if not _is_cjk(ch) and ch != " ":
                    is_formula[i + 1] = True

    segments = []
    start = None
    for i in range(n):
        if is_formula[i]:
            if start is None:
                start = i
        else:
            if start is not None and i - start >= 2:
                segments.append((start, i))
            start = None
    if start is not None and n - start >= 2:
        segments.append((start, n))

    return segments
