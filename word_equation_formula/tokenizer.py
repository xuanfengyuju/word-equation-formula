"""First pass: tokenization."""

from .constants import SUB, SUP, GRK, FUNC, CIRCLED


def tknz(text: str) -> list:
    tokens = []
    i = 0
    n = len(text)

    while i < n:
        ch = text[i]
        if ch == " ":
            i += 1
            continue
        if ch in SUP:
            tokens.append(("sup", SUP[ch]))
            i += 1
            continue
        if ch in SUB:
            tokens.append(("sub", SUB[ch]))
            i += 1
            continue
        if ch in GRK:
            tokens.append(("greek", ch))
            i += 1
            continue
        if ch in CIRCLED:
            tokens.append(("word", ch, False))
            i += 1
            continue
        if ch == "_":
            j = i + 1
            while j < n and (text[j].isalpha() or text[j].isdigit()):
                j += 1
            for c in text[i + 1 : j]:
                tokens.append(("sub", c))
            i = j
            continue
        if ch == "[" and i > 0:
            close = text.find("]", i + 1)
            if close > 0 and close - i <= 10:
                inner = text[i + 1 : close]
                if all(c.isalpha() or c.isdigit() or c in CIRCLED for c in inner):
                    for c in inner:
                        tokens.append(("sub", c))
                    i = close + 1
                    continue
        if ch == "(" and i > 0 and (text[i - 1].isalpha() or text[i - 1] in CIRCLED):
            ws = i
            while ws > 0 and text[ws - 1].isalpha():
                ws -= 1
            word = text[ws:i]
            if word not in FUNC:
                depth = 1
                ci = i + 1
                while ci < n and depth > 0:
                    if text[ci] == "(":
                        depth += 1
                    elif text[ci] == ")":
                        depth -= 1
                    ci += 1
                close = ci - 1 if depth == 0 else -1
                if close > 0:
                    inner = text[i + 1 : close]
                    valid = all(
                        not (c in "\u00d7\u00b7," or ord("\u4e00") <= ord(c) <= ord("\u9fff"))
                        for c in inner
                    )
                    if valid and inner and len(inner) <= 10:
                        for c in inner:
                            if c in SUP:
                                tokens.append(("sup", SUP[c]))
                            else:
                                tokens.append(("sub", c))
                        i = close + 1
                        continue
        if ch in "()":
            tokens.append(("op", ch))
            i += 1
            continue
        if ch.isalpha():
            j = i + 1
            while (
                j < n
                and text[j].isalpha()
                and text[j] not in SUB
                and text[j] not in SUP
                and text[j] not in GRK
            ):
                j += 1
            word = text[i:j]
            if j < n and text[j].isdigit() and text[j] not in SUP and text[j] not in SUB and len(word) == 1:
                tokens.append(("word", word, word not in FUNC))
                k = j
                while k < n and text[k].isdigit():
                    k += 1
                for d in text[j:k]:
                    tokens.append(("sub", d))
                i = k
                continue
            tokens.append(("word", word, word not in FUNC))
            i = j
            continue
        if ch.isdigit():
            j = i
            while j < n and text[j].isdigit():
                j += 1
            tokens.append(("word", text[i:j], False))
            i = j
            continue
        if ch in "=+-/|\u00d7\u00b7<>,[]":
            tokens.append(("op", ch))
            i += 1
            continue
        i += 1
    return tokens
